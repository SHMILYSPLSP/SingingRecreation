# 唱歌娱乐 / Singing Recreation · RimWorld 1.7

这是 SHMILY 的唱歌娱乐模组与官方歌曲清单。**下载：请使用 [Releases](https://github.com/SHMILYSPLSP/SingingRecreation/releases/latest)**，不是 Code → Download ZIP。

## 玩家使用
1. 从 Releases 下载 `SingingRecreation-2.1.1-RimWorld1.7-Player.zip`，解压单层 `SingingRecreation_1.7` 到 RimWorld/Mods；先备份存档，旧版不要与新版一同启用。
2. 游戏内打开「唱歌娱乐 · 音乐」，选择「使用作者官方清单」，音乐来源选「仅云端」或「混合」。启用实际音乐、自动检查、缓存以及离线播放。默认仅本地，不强迫联网。
3. 之后作者上传新歌，无需重新下载模组；载入游戏时和游戏运行期间每 15 分钟自动后台更新，或点击「立即检查云端更新」。若云端还没有歌曲，原唱歌和普通心情依旧有效。
4. 播放作者已校验歌曲时，演唱者心情恢复至 100%（每连续唱歌会话一次），半径 7 格内的合格殖民者获得持续一天的 +40 心情。自选本地/其他云端歌曲保留原有唱歌心情、不获得作者额外祝福。
5. 下载后可阅读包内详细 README。目标为 RimWorld 1.7；已进行 1.7.5041 编译、离线回归及包校验，实机声音与存读档仍待验收。

## 作者如何发布新歌
- 打开 [Music](https://github.com/SHMILYSPLSP/SingingRecreation/tree/main/Music) → Add file → Upload files，把自己有权公开分发的 WAV/OGG/MP3 上传并 Commit changes。文件名支持中文；网页单文件大小受 GitHub 限制，较大普通 Git 文件可使用 Git CLI。请勿使用 Git LFS 指针。
- GitHub Actions 监听 `Music/`、自动生成并提交根目录的 `manifest.json`。在 Actions 中检查 **Refresh official music catalog** 是否成功。若有错误请按日志修正；也可点 Run workflow 手动重跑。
- 同路径替换歌曲会更新哈希和版本；改名视作新曲；删除曲目后玩家下一次成功更新会移出列表，旧文件可由玩家手动清理缓存。不要手工编辑自动生成清单。
- 自动清单作者字段是 SHMILY；版本取 SHA-256 前缀，未知时长填 0，实际播放时解码。单文件限 100 MiB，单清单最大 1 MiB/1000 首，总大小最大 4 GiB。
- 目前官方曲库为**空库**，没有上传任何歌曲。歌曲由作者以后加入。
- 官方清单直链：[manifest.json](https://raw.githubusercontent.com/SHMILYSPLSP/SingingRecreation/main/manifest.json)。
- 模组二进制更新仍需玩家从 Releases 下载；自动更新只针对音乐资源。音频版权和发布许可由作者逐曲管理。

## 许可
模组保留所有权利，不授予额外开源或再分发许可；自 GitHub 下载该发布版用于游戏是作者的发布目的。第三方游戏、引擎、音乐与封面权利归其对应权利人。发行包不含游戏程序集、不含歌曲。
