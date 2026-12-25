# Git 推送代理配置与常见问题

> 适用场景：本机使用 Clash（系统代理 `127.0.0.1:7897`），在 PowerShell / VSCode 终端执行 `git push` 到 GitHub 时出现 `Empty reply from server`、`schannel: failed to receive handshake, SSL/TLS connection failed` 或 `CONNECT tunnel failed, response 502` 等错误。
> 配套文档：`Git项目体验流程.md`（完整实操流程）。

---

## 一、问题背景与原因

本机同时存在两个代理：

| 代理地址 | 来源 | 对 github.com 的表现 |
| --- | --- | --- |
| `127.0.0.1:7897` | Windows 系统代理（Clash） | 正常，`https://github.com` 返回 200 OK |
| `127.0.0.1:14450` | WorkBuddy 会话注入的 `HTTP_PROXY` / `HTTPS_PROXY` 环境变量 | CONNECT 隧道后 TLS 握手超时或返回 502 |

Git 默认不读 Windows 系统代理（WinINET），而是读环境变量 `HTTP_PROXY` / `HTTPS_PROXY`，因此在继承了 `14450` 的终端里 push 会失败。**让 Git 显式使用 7897 即可解决**。

---

## 二、配置方法

### 方式 A：一次性全局配置（推荐）

在任意 PowerShell 终端执行一次：

```powershell
git config --global http.proxy http://127.0.0.1:7897
git config --global https.proxy http://127.0.0.1:7897
```

配置后直接 `git push -u origin dev` 即可，不必每次带代理参数。

### 方式 B：只对当前仓库配置

```powershell
git config --local http.proxy http://127.0.0.1:7897
git config --local https.proxy http://127.0.0.1:7897
```

仅影响当前所在仓库（写入 `.git/config`，不会提交进版本库）。

### 方式 C：临时单次指定（不改任何配置）

```powershell
git -c http.proxy=http://127.0.0.1:7897 -c https.proxy=http://127.0.0.1:7897 push -u origin dev
```

适合临时测试或在不想改配置的环境中推送。

### 核对配置是否生效

```powershell
git config --global --get http.proxy
git config --global --get https.proxy
git config --list --show-origin | Select-String "proxy"
```

---

## 三、常见问题解答

### Q1：以后每次 push，是否每次输入都要重新配置？

**不需要。** `git config --global` 会把设置写入用户主目录的配置文件 `C:\Users\HUAWEI\.gitconfig`，是**持久保存**的。关闭终端、重启 VSCode、重启电脑后都依然有效，之后每次 `git push` 直接运行即可。

只有在以下情况才需要改一次：
- Clash 的监听端口变了（例如从 `7897` 改成其他端口）→ 用新端口重新执行方式 A 的两条命令覆盖即可；
- 不再使用 Clash → 按 Q4 清除配置。

另外，GitHub 的用户名 + token 认证也只需首次输入，Windows 凭据管理器会记住；token 过期后可在「控制面板 → 凭据管理器 → Windows 凭据」中删除 `git:https://github.com` 条目，再 push 时重新输入。

### Q2：是否每个终端都要配置一次？

**不需要。** 这份配置写在用户级 `.gitconfig` 里，所有终端共用同一份文件。在 PowerShell、VSCode 集成终端、Git Bash、WorkBuddy 终端中**任意一处**设置一次，其他终端都会读到。

补充说明：显式配置的 `http.proxy` 优先级**高于**终端环境变量 `HTTP_PROXY` / `HTTPS_PROXY`，所以即使 WorkBuddy 会话里注入了 `14450`，设置了全局 `7897` 后 Git 仍会走 `7897`。如果某个终端仍报代理错误，可先检查该终端实际生效的配置：

```powershell
git config --list --show-origin | Select-String "proxy"
echo $env:HTTP_PROXY
```

### Q3：这个全局配置是针对本地这一个仓库，还是全局所有仓库？

**是所有仓库。** `--global` 是**用户级**配置，对当前 Windows 用户下**所有 Git 仓库**生效（包括以后新建或克隆的其他项目）。

Git 配置的优先级从高到低为：

| 级别 | 参数 | 保存位置 | 作用范围 |
| --- | --- | --- | --- |
| 仓库级 | `--local`（默认） | 当前仓库 `.git/config` | 仅当前仓库 |
| 用户级 | `--global` | `C:\Users\HUAWEI\.gitconfig` | 当前用户的所有仓库 |
| 系统级 | `--system` | Git 安装目录 `etc\gitconfig` | 本机所有用户 |

如果只想让当前这个演示仓库走代理，把 `--global` 换成 `--local`（即方式 B），就不会影响其他项目。

### Q4：后续不用 Clash 了，恢复命令怎么弄？

按当初配置时用的级别清除即可。

如果当时用的是**全局配置**（方式 A）：

```powershell
git config --global --unset http.proxy
git config --global --unset https.proxy
git config --global --list    # 核对已无 proxy 条目
```

如果当时用的是**仓库级配置**（方式 B）：

```powershell
git config --local --unset http.proxy
git config --local --unset https.proxy
```

如果用的是**临时单次指定**（方式 C），无需恢复——它不写入任何配置文件，只对那一条命令生效。

清除后，Git 会回到默认网络行为（直连，或读取终端环境变量中的代理）。若届时换成了其他代理软件，把上面配置命令里的端口换成新端口即可，不必先清除再设置。

---

## 四、后续演示可选步骤

`dev` 分支已推送到 GitHub，接下来可任选一条路径继续演示合并：

### 路径 1：GitHub 网页发起 Pull Request（推荐，贴近团队协作）

打开 `https://github.com/GlaringLei/gitTestPresentation/pull/new/dev` → base 选 `main`、compare 选 `dev` → 填标题（如 `test: 合并 dev 分支单元测试`）与说明 → **Create pull request** → 评审通过后 **Merge pull request** → 在网页点击 **Delete branch**，本地再执行：

```powershell
git checkout main
git pull origin main
git branch -d dev
```

### 路径 2：本地合并后推送

```powershell
git checkout main
git pull origin main
git merge --no-ff dev -m "merge: 合并 dev 分支到 main"
git push origin main
git branch -d dev
git push origin --delete dev
```

---

## 五、报错排查速查

| 现象 | 检查方向 |
| --- | --- |
| `Empty reply from server` | Git 走了不通的代理；核对 `git config --list --show-origin \| Select-String proxy` |
| `schannel: failed to receive handshake` | SChannel 后端与代理不兼容；可临时试 `git -c http.sslBackend=openssl push` |
| `CONNECT tunnel failed, response 502` | Clash 未运行或端口不对；确认 `127.0.0.1:7897` 正在监听 |
| `Authentication failed` | 用户名填 GitHub 用户名、密码填 token；必要时清除 Windows 凭据管理器中的旧凭据 |
| 想快速验证连通性 | `curl -x http://127.0.0.1:7897 -I https://github.com` 应返回 `HTTP/1.1 200 OK` |
