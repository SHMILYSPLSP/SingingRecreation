"""Create metadata for local author-owned tracks. No audio decoding, uploads, or network."""
from __future__ import annotations
import argparse, hashlib, json, os, re, tempfile
from pathlib import Path
from urllib.parse import quote

EXTS={".mp3",".ogg",".wav"}
def catalog(root: Path, repo: str, ref: str, author: str):
    root = root.resolve(strict=True)
    seg=r"[A-Za-z0-9][A-Za-z0-9._-]*"
    if not re.fullmatch(f"{seg}/{seg}", repo) or not re.fullmatch(seg, ref):
        raise ValueError("Use OWNER/REPO and one plain GitHub branch, tag or commit (no slashes).")
    if not author.strip(): raise ValueError("Author is empty.")
    url=f"https://raw.githubusercontent.com/{repo}/{ref}/"
    music=root/"Music"
    def linked(p): return p.is_symlink() or getattr(p, "is_junction", lambda:False)()
    if not music.is_dir() or linked(music): raise ValueError("Expected a real Music directory.")
    files=[]
    for folder, dirs, names in os.walk(music, followlinks=False):
        d=Path(folder)
        dirs[:] = sorted(n for n in dirs if not linked(d/n))
        for n in names:
            f=d/n
            if f.suffix.lower() in EXTS and not linked(f) and f.is_file() and f.resolve().is_relative_to(root):
                files.append(f)
    if len(files)>1000: raise ValueError("Too many tracks.")
    entries=[]; total=0
    for f in sorted(files,key=lambda p:p.relative_to(root).as_posix()):
        rel=f.relative_to(root).as_posix()
        size=f.stat().st_size
        total+=size
        if not (0<size<=100<<20) or total>4<<30: raise ValueError(f"Outside client size limits: {rel}")
        if not f.stem.strip() or len(f.stem.encode('utf-16-le'))//2>200: raise ValueError(f"Title too long or empty: {rel}")
        with f.open("rb") as stream: h=hashlib.file_digest(stream,"sha256").hexdigest()
        track="t-"+hashlib.sha256(rel.encode()).hexdigest()[:24]
        entries.append(dict(id=track, title=f.stem, author=author.strip(), url=url+quote(rel, safe='/'),
            format=f.suffix[1:].lower(), size=size, duration=0, version=h[:16], sha256=h.upper(), coverUrl=""))
    data=(json.dumps({"tracks":entries},ensure_ascii=False,indent=2)+"\n").encode()
    if len(data)>1<<20: raise ValueError("JSON exceeds client limit.")
    return data,url+"manifest.json"
def write(root:Path,data:bytes,replace:bool):
    target=root/"manifest.json"
    if not replace:
        with target.open("xb") as f:f.write(data)
    else:
        with tempfile.NamedTemporaryFile(dir=root,suffix=".tmp",delete=False) as f:
            part=Path(f.name);f.write(data)
        try: os.replace(part,target)
        finally: part.unlink(missing_ok=True)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path,help="Repository working directory containing Music/")
    p.add_argument("--repo",required=True,help="Your actual GitHub owner/repository")
    p.add_argument("--ref",default="main");p.add_argument("--author",default="SHMILY")
    p.add_argument("--replace",action="store_true",help="Replace this repository's existing manifest.json; back up manually edited metadata first")
    a=p.parse_args()
    data,url=catalog(a.root,a.repo,a.ref,a.author)
    write(a.root,data,a.replace)
    print("Local manifest:",a.root/"manifest.json")
    print("After you publish and verify your repository, put this exact URL in Config/AuthorCatalog.url:",url)
if __name__=="__main__":main()
