# Sourced by the G02 scripts.
set -euo pipefail
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$root/vendor/motion-educator"
cache="$root/out/runtime"
export PLAYWRIGHT_BROWSERS_PATH="$cache/browser" XDG_CACHE_HOME="$cache/cache" npm_config_cache="$cache/npm"
export LD_LIBRARY_PATH="$cache/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export NODE_PATH="$cache/node_modules${NODE_PATH:+:$NODE_PATH}"
export LP_NUM_THREADS=2
engine() (
  cd kit/tools
  tool=$1
  shift
  # Keep import.meta.url relative to kit/tools. Adapt only the two launch settings.
  angle=vulkan
  if [[ -f "$cache/use-swiftshader" ]]; then angle=swiftshader; fi
  sed "s/use-angle=vulkan/use-angle=$angle/g;s|\"/usr/share/vulkan/icd.d/lvp_icd.json\"|process.env.G02_ICD|" "$tool.mjs" |
    G02_ICD="$cache/usr/share/vulkan/icd.d/lvp_icd.json" node --input-type=module - "$@"
)
