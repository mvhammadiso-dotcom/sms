#!/data/data/com.termux/files/usr/bin/bash
# MROS SMS — Termux'dan yangilash.
#
# Ishlatish:
#   bash smsyangilash.sh                 # Downloads papkasidagi eng yangi MROS-Xabarlar*.zip
#   bash smsyangilash.sh ~/fayl.zip      # aniq zip fayl
#   bash smsyangilash.sh https://...zip  # zipni internetdan yuklab oladi
#
# Nima qiladi: zipni GitHub repodagi MROS-Xabarlar.zip o'rniga qo'yadi, commit qilib main'ga push qiladi.
# GitHub Actions APK yig'adi va Releases'ga chiqaradi → ilovada: Sozlamalar → Yangilanishlar.
#
# Birinchi marta GitHub token so'raladi (github.com → Settings → Developer settings →
# Personal access tokens → Tokens (classic) → "repo" va "workflow" belgilari). Token ~/.sms_token da saqlanadi.

set -euo pipefail

REPO="${SMS_REPO:-mvhammadiso-dotcom/sms}"
BRANCH="${SMS_BRANCH:-main}"
DIR="${SMS_DIR:-$HOME/sms}"
TOKEN_FILE="$HOME/.sms_token"

yashil() { printf '\033[1;32m%s\033[0m\n' "$*"; }
sariq()  { printf '\033[1;33m%s\033[0m\n' "$*"; }
qizil()  { printf '\033[1;31m%s\033[0m\n' "$*" >&2; }

# 1) kerakli dasturlar
for p in git curl unzip; do
  if ! command -v "$p" >/dev/null 2>&1; then
    sariq "→ $p o'rnatilmoqda…"
    pkg install -y "$p" >/dev/null
  fi
done

# 2) zipni topish
SRC="${1:-}"
ZIP=""
if [ -n "$SRC" ] && [[ "$SRC" == http* ]]; then
  ZIP="$(mktemp -d)/MROS-Xabarlar.zip"
  sariq "→ Zip yuklanmoqda: $SRC"
  curl -fL --retry 3 -o "$ZIP" "$SRC"
elif [ -n "$SRC" ]; then
  ZIP="$SRC"
else
  if [ ! -d "$HOME/storage/downloads" ]; then
    sariq "→ Xotiraga ruxsat kerak. Ruxsat bering va skriptni qayta ishga tushiring."
    termux-setup-storage || true
    exit 1
  fi
  ZIP="$(ls -t "$HOME"/storage/downloads/MROS-Xabarlar*.zip "$HOME"/storage/downloads/*/MROS-Xabarlar*.zip 2>/dev/null | head -n 1 || true)"
fi
if [ -z "$ZIP" ] || [ ! -f "$ZIP" ]; then
  qizil "Zip topilmadi. MROS-Xabarlar.zip ni Downloads papkasiga yuklab oling yoki yo'lini yozing:"
  qizil "  bash smsyangilash.sh /sdcard/Download/MROS-Xabarlar.zip"
  exit 1
fi
if ! unzip -tq "$ZIP" >/dev/null 2>&1; then
  qizil "Zip buzilgan yoki to'liq yuklanmagan: $ZIP"
  exit 1
fi
if ! unzip -l "$ZIP" | grep -q "settings.gradle.kts"; then
  qizil "Bu zip ichida loyiha yo'q (settings.gradle.kts topilmadi): $ZIP"
  exit 1
fi
yashil "✓ Zip: $ZIP"

# 3) GitHub token
TOKEN="${GH_TOKEN:-}"
if [ -z "$TOKEN" ] && [ -f "$TOKEN_FILE" ]; then TOKEN="$(cat "$TOKEN_FILE")"; fi
if [ -z "$TOKEN" ]; then
  echo "GitHub token kiriting (ekranda ko'rinmaydi):"
  read -rs TOKEN
  echo
  [ -z "$TOKEN" ] && { qizil "Token kiritilmadi"; exit 1; }
  printf '%s' "$TOKEN" > "$TOKEN_FILE"
  chmod 600 "$TOKEN_FILE"
fi
URL="https://x-access-token:${TOKEN}@github.com/${REPO}.git"

# 4) repo: yo'q bo'lsa klon, bor bo'lsa eng so'nggi holatga keltirish
if [ ! -d "$DIR/.git" ]; then
  sariq "→ Repo yuklanmoqda…"
  git clone --depth 20 -b "$BRANCH" "$URL" "$DIR"
else
  git -C "$DIR" remote set-url origin "$URL"
  git -C "$DIR" fetch --depth 20 origin "$BRANCH"
  git -C "$DIR" checkout -q "$BRANCH" 2>/dev/null || git -C "$DIR" checkout -q -b "$BRANCH" "origin/$BRANCH"
  git -C "$DIR" reset -q --hard "origin/$BRANCH"
fi
cd "$DIR"
git config user.name  >/dev/null 2>&1 || git config user.name  "MROS Termux"
git config user.email >/dev/null 2>&1 || git config user.email "termux@mros.local"

# 5) zip + uning ichidagi workflow va shu skriptni joyiga qo'yish
cp -f "$ZIP" MROS-Xabarlar.zip
TMP="$(mktemp -d)"
unzip -q -o MROS-Xabarlar.zip ".github/workflows/build.yml" "smsyangilash.sh" -d "$TMP" 2>/dev/null || true
if [ -f "$TMP/.github/workflows/build.yml" ]; then
  mkdir -p .github/workflows
  WF=".github/workflows/blank.yml"
  [ -f "$WF" ] || WF=".github/workflows/build.yml"
  cp -f "$TMP/.github/workflows/build.yml" "$WF"
fi
[ -f "$TMP/smsyangilash.sh" ] && cp -f "$TMP/smsyangilash.sh" smsyangilash.sh
rm -rf "$TMP"

git add -A
if git diff --cached --quiet; then
  sariq "O'zgarish yo'q — repodagi zip allaqachon shu versiya."
  exit 0
fi
git commit -q -m "Yangilash: $(date '+%Y-%m-%d %H:%M') (Termux)"

sariq "→ GitHub'ga yuborilmoqda…"
ok=0
for i in 1 2 3 4; do
  if git push -q origin "$BRANCH"; then ok=1; break; fi
  sariq "  qayta urinish ($i)…"
  sleep $((i * 3))
done
if [ "$ok" != 1 ]; then
  qizil "Push bo'lmadi. Token to'g'riligini va 'repo' + 'workflow' ruxsatlari borligini tekshiring."
  qizil "Tokenni almashtirish: rm ~/.sms_token && bash smsyangilash.sh"
  exit 1
fi

yashil "✓ Yuborildi! APK 5–8 daqiqada tayyor bo'ladi:"
echo "   https://github.com/${REPO}/actions"
echo "   So'ng ilovada: Sozlamalar → Yangilanishlar → O'rnatish"
