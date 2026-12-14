#!/usr/bin/env bash
source "$(dirname "$0")/runtime.sh"
[[ $(uname -m) == x86_64 && $(cat /etc/debian_version) == 13.* ]]
mkdir -p "$cache"
npm ci --no-audit --no-fund
npm install --prefix "$cache" --no-audit --no-fund playwright@1.62.1
"$cache/node_modules/.bin/playwright" install chromium --only-shell
curl -fsSL --retry 3 https://deb.debian.org/debian/pool/main/m/mesa/mesa-vulkan-drivers_25.0.7-2+deb13u1_amd64.deb -o "$cache/mesa.deb"
echo "caf2f7d296b7522efe74e40a74bce762a3ce84c33b53b5e54e1248ac2e0a13a5  $cache/mesa.deb" | sha256sum -c -
dpkg-deb -x "$cache/mesa.deb" "$cache"
sed -i "s|libvulkan_lvp.so|$cache/usr/lib/x86_64-linux-gnu/libvulkan_lvp.so|" "$cache/usr/share/vulkan/icd.d/lvp_icd.json"
bash kit/audio/fetch.sh
rm -f "$cache/use-swiftshader"
if ! engine doctor >"$cache/mesa.log" 2>&1; then
  cat "$cache/mesa.log"
  grep -q 'MISSING .*WebGL2' "$cache/mesa.log" || exit 1
  touch "$cache/use-swiftshader"
fi
bash "$root/scripts/check-environment.sh"
