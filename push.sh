#!/data/data/com.termux/files/usr/bin/bash
# Kullanım: bash push.sh KULLANICI/REPO   (örn: bash push.sh hayat800208/bir-avukat-ol)
set -e
REPO="${1:?Repo ver: KULLANICI/REPO}"
[ -d .git ] || git init -b main
git config user.name >/dev/null || git config user.name "avukat"
git config user.email >/dev/null || git config user.email "avukat@example.com"
git add -A
git commit -m "Bir Avukat Ol APK" || true
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$REPO.git"
git push -u origin main --force
echo "Bitti! GitHub > Actions sekmesinden build'i izle."
