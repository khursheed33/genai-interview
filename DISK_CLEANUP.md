# Disk Cleanup Guide (MacBook Air, AI/ML + Dev work)

Use this when your SSD is filling up. Work **top to bottom**: the early steps free the most space with the least risk.

> **Golden rules**
> 1. Measure first, delete second. Never delete blindly.
> 2. Prefer deleting things that can be **re-downloaded or rebuilt** (caches, models, `.venv`, `node_modules`, Docker images).
> 3. Never delete your own source code, notebooks, or datasets you can't re-download without a backup.
> 4. Avoid `sudo rm -rf`. A typo can wipe real data.
> 5. Keep at least **15-20% of the disk free**. macOS gets slow and unstable below ~10 GB.

---

## 0. Emergency mode (less than 5 GB free)

Do these first, in this order:

1. Empty the Trash (Finder > Empty Trash).
2. `ollama list`, then `ollama rm <model>` for the largest models you don't use.
3. `docker system prune -a` (see section 3; removes unused images).
4. `huggingface-cli delete-cache` (pick old models).
5. `uv cache clean` and `brew cleanup -s`.
6. Restart the Mac (clears temporary files and swap).

---

## 1. Find out what is using space

### Overall free space
```bash
df -h /
```
GUI: System Settings > General > Storage.

### Biggest folders in your home directory
```bash
du -hd1 ~ 2>/dev/null | sort -h | tail -15
```

### Interactive explorer (recommended)
```bash
brew install ncdu
ncdu ~            # arrows to navigate, d to delete, q to quit
```
GUI alternatives: **GrandPerspective** (free), **DaisyDisk** (paid).

### Non-destructive report script
Save as `scripts/disk_report.sh`, then run `bash scripts/disk_report.sh`. It **only reports sizes**; it deletes nothing.

```bash
#!/usr/bin/env bash
# Non-destructive disk usage report for common AI/dev space hogs
show() { [ -e "$1" ] && printf "%-8s %s\n" "$(du -sh "$1" 2>/dev/null | cut -f1)" "$1"; }

echo "== Free space =="; df -h / | tail -1
echo; echo "== AI / ML =="
show ~/.ollama
show ~/.cache/huggingface
show ~/.cache/torch
show ~/.cache/uv
show ~/Library/Caches/pip
echo; echo "== Dev tools =="
show ~/Library/Containers/com.docker.docker
show ~/.docker
show "$(brew --cache 2>/dev/null)"
show ~/.npm
show ~/.gradle
show ~/Library/Android/sdk
show ~/.android/avd
show ~/Library/Developer/Xcode/DerivedData
echo; echo "== macOS =="
show ~/Library/Caches
show ~/Downloads
show ~/.Trash
echo; echo "== Project clutter (adjust path) =="
find ~/PROJECTS -type d \( -name .venv -o -name node_modules -o -name .ipynb_checkpoints \) -prune -exec du -sh {} + 2>/dev/null | sort -h | tail -15
```

---

## 2. AI / ML space hogs (usually the biggest)

### 2.1 Ollama models (often 5-20 GB each)
```bash
ollama list                 # shows each model and its size
ollama rm <model-name>      # delete one model
```
Models live in `~/.ollama/models`. Re-pulling is always possible, so delete freely. Keep one or two models you actually use.

### 2.2 Hugging Face cache (also used by MLX and transformers)
Location: `~/.cache/huggingface/hub`
```bash
huggingface-cli scan-cache      # list cached models with sizes
huggingface-cli delete-cache    # interactive picker to remove them
```
(Install with `uv pip install -U "huggingface_hub[cli]"` if the command is missing. Newer versions also offer `hf cache` commands.)

### 2.3 PyTorch and dataset caches
```bash
du -sh ~/.cache/torch
rm -rf ~/.cache/torch/hub          # downloaded pretrained weights (re-downloadable)
```
Datasets downloaded by torchvision or scikit-learn into project folders (`data/`, `~/scikit_learn_data`) can be deleted and re-downloaded if you keep download scripts.

### 2.4 Python package caches
```bash
uv cache dir                # where it lives
uv cache prune              # remove unused entries (safe)
uv cache clean              # remove everything (safe; re-downloads later)
pip cache purge             # if you used pip
```

### 2.5 Old virtual environments (each can be 1-6 GB with PyTorch)
Find them:
```bash
find ~/PROJECTS -type d -name .venv -prune -exec du -sh {} + | sort -h
```
Delete the ones for projects you aren't working on, and recreate them later with `uv sync` or `uv pip install -r requirements.txt`.
> Always keep `pyproject.toml`, `uv.lock` or `requirements.txt` so environments can be rebuilt.

### 2.6 Training leftovers
Common space wasters: checkpoints, fused models, adapters, GGUF conversions, `runs/` and `wandb/` logs, full-precision (fp16/fp32) copies.
- Keep only the **best** checkpoint plus the **final** adapter.
- Keep the 4-bit quantized version for inference; delete the full-precision copy once you've converted and verified it.
- Delete old experiment folders after recording results (metrics, config, notes) in a small text file.
- Jupyter junk:
```bash
find ~/PROJECTS -name .ipynb_checkpoints -type d -prune -exec rm -rf {} +
```

### 2.7 Datasets
- Keep raw datasets only if you can't re-download them.
- Compress rarely used data: `tar -czf data_old.tar.gz data_old/ && rm -rf data_old/`
- Store big datasets on an external drive (see section 6).

---

## 3. Developer tools

### Docker (can silently grow to 20+ GB)
```bash
docker system df                 # what is using space
docker container prune           # remove stopped containers
docker image prune -a            # remove unused images
docker builder prune             # remove build cache
docker system prune -a           # all of the above in one go
docker volume prune              # WARNING: deletes data in unused volumes (databases!)
```
Check `docker volume ls` before pruning volumes. You can also cap the disk size in Docker Desktop > Settings > Resources.

### Homebrew
```bash
brew cleanup -s       # remove old versions and cache
brew autoremove       # remove unused dependencies
brew list             # review what's installed; uninstall what you don't use
```

### Node.js
```bash
npm cache clean --force
find ~/PROJECTS -name node_modules -type d -prune -exec du -sh {} + | sort -h
# delete node_modules in old projects, then `npm install` again when needed
```

### Android Studio / SDK (often 10-30 GB)
- Open Android Studio > Settings > Android SDK / Device Manager.
- Remove old **system images**, old **platform versions**, and unused **emulators (AVDs)**.
- Gradle cache: `du -sh ~/.gradle/caches`. It's safe to delete; it rebuilds on the next build (the next build will be slower).
- AVD files: `~/.android/avd`

### Xcode (only if installed)
```bash
rm -rf ~/Library/Developer/Xcode/DerivedData
xcrun simctl delete unavailable
```

### Databases (PostgreSQL / MongoDB)
Drop test databases you no longer need (`DROP DATABASE name;` in psql, or `db.dropDatabase()` in mongosh). Check sizes before dropping.

---

## 4. macOS system cleanup

- **Trash**: empty it. Files in the Trash still use space.
- **Downloads folder**: delete old `.dmg`, `.pkg` and `.zip` installers.
- **Storage settings**: System Settings > General > Storage shows recommendations and large files.
- **App caches** (safe, apps rebuild them; close the app first):
```bash
du -hd1 ~/Library/Caches | sort -h | tail -10
# delete the contents of a specific app's cache folder, not the whole Caches folder
```
- **Local Time Machine snapshots** (if you use Time Machine):
```bash
tmutil listlocalsnapshots /
sudo tmutil deletelocalsnapshots <date-from-list>
```
- **Unused apps**: drag to Trash, then remove leftovers in `~/Library/Application Support/<AppName>`.
- **iCloud/Photos/Messages attachments**: check Storage settings for large ones.
- **"System Data" is huge**: usually caches, snapshots and logs. A restart plus the steps above usually shrinks it.

---

## 5. Safe vs. careful

| Safe to delete (re-creatable) | Be careful (check first) | Never delete |
|---|---|---|
| Ollama models | Docker volumes (database data) | Source code, notebooks you wrote |
| Hugging Face / torch / uv / pip / npm caches | Datasets you can't re-download | `~/Library` system folders you don't understand |
| `.venv`, `node_modules` (if lockfile exists) | Fine-tuned adapters you want to keep | Anything under `/System`, `/Library` |
| `.ipynb_checkpoints`, `DerivedData` | Local databases with real data | Git `.git` folders |
| Old Docker images/build cache | Android AVD you still use | Password/key files (`~/.ssh`) |

---

## 6. Move big things to an external SSD instead of deleting

Useful when you want to keep many models.

```bash
# Hugging Face models
export HF_HOME=/Volumes/ExternalSSD/huggingface     # add to ~/.zshrc to make permanent

# Ollama models (menu-bar app): set then restart Ollama
launchctl setenv OLLAMA_MODELS "/Volumes/ExternalSSD/ollama"
```
Move the existing folder over first (`mv ~/.ollama/models /Volumes/ExternalSSD/ollama`) so you don't have to re-download. Use a fast SSD (USB 3.2 / Thunderbolt); slow drives make model loading painful.

---

## 7. Prevention habits

- **Monthly 10-minute routine**: run `scripts/disk_report.sh`, then `ollama list`, `docker system df`, `brew cleanup -s`, empty Trash.
- Keep a short **MODELS.md** listing which models you keep and why; delete the rest.
- Add `data/`, `models/`, `checkpoints/`, `.venv/`, `runs/`, `wandb/` to `.gitignore`, and keep a `download_data.sh` script so data is reproducible.
- Prefer **4-bit quantized** models for local use; avoid keeping several versions of the same model.
- Experiment on **small subsets** of data first.
- Use one shared uv cache instead of many duplicated environments.
- Keep at least **15-20% free space**.

---

## 8. Quick command cheat sheet

```bash
df -h /                                   # free space
du -hd1 ~ | sort -h | tail -15            # biggest home folders
ncdu ~                                    # interactive explorer
ollama list && ollama rm <model>          # models
huggingface-cli delete-cache              # HF cache
uv cache prune                            # uv cache
docker system df && docker system prune -a
brew cleanup -s && brew autoremove
npm cache clean --force
```