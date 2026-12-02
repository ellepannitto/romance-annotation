#!/usr/bin/env bash
# Clone all Universal Dependencies Romance treebanks listed in treebank-list.tsv
# into ./treebanks/ (which is gitignored so treebank data stays off GitHub).
#
# Usage:
#   ./scripts/clone-treebanks.sh              # clone all 51 treebanks (shallow, 8 parallel jobs)
#   ./scripts/clone-treebanks.sh --update     # also git pull already-cloned treebanks
#   ./scripts/clone-treebanks.sh --branch dev # clone a specific branch (default: repo default / v2.19 master)
#   ./scripts/clone-treebanks.sh --jobs 4     # customize parallelism

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
TSV_FILE="$ROOT_DIR/treebank-list.tsv"
DEST_DIR="$ROOT_DIR/treebanks"

UPDATE=0
BRANCH=""
JOBS=8

while [[ $# -gt 0 ]]; do
  case "$1" in
    --update)
      UPDATE=1
      shift
      ;;
    --branch)
      BRANCH="$2"
      shift 2
      ;;
    --jobs|-j)
      JOBS="$2"
      shift 2
      ;;
    -h|--help)
      sed -n '2,10p' "$0" | sed 's/^# \?//'
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

if ! command -v git >/dev/null 2>&1; then
  echo "Error: git is required to clone the treebanks." >&2
  exit 1
fi

if [[ ! -f "$TSV_FILE" ]]; then
  echo "Error: $TSV_FILE not found." >&2
  exit 1
fi

mkdir -p "$DEST_DIR"

# Extract all GitHub repository URLs from treebank-list.tsv
URLS=()
while IFS= read -r url; do
  [[ -n "$url" ]] && URLS+=("$url")
done < <(grep -oE 'https://github\.com/UniversalDependencies/UD_[A-Za-z0-9_]+-[A-Za-z0-9_]+' "$TSV_FILE" | sort -u)

echo "Found ${#URLS[@]} treebanks in treebank-list.tsv"
echo "Target directory: $DEST_DIR (jobs=$JOBS${BRANCH:+, branch=$BRANCH}${UPDATE:+, update=$UPDATE})"

clone_one() {
  local url="$1"
  local repo
  repo="$(basename "$url")"
  local target="$DEST_DIR/$repo"

  if [[ -d "$target/.git" ]]; then
    if [[ "$UPDATE" -eq 1 ]]; then
      if git -C "$target" pull --ff-only --quiet 2>/dev/null; then
        echo "  [UPDATED] $repo"
      else
        echo "  [SKIP]    $repo (could not fast-forward)"
      fi
    else
      echo "  [CACHED]  $repo"
    fi
    return 0
  fi

  local args=(clone --depth 1 --single-branch --quiet)
  if [[ -n "$BRANCH" ]]; then
    args+=(--branch "$BRANCH")
  fi

  if git "${args[@]}" "${url}.git" "$target" 2>/dev/null; then
    local count
    count=$(find "$target" -maxdepth 1 -name '*.conllu' | wc -l | tr -d ' ')
    echo "  [OK]      $repo ($count .conllu files)"
  else
    # Fallback to dev branch for newly added / pre-release treebanks
    if [[ -z "$BRANCH" ]] && git clone --depth 1 --single-branch --branch dev --quiet "${url}.git" "$target" 2>/dev/null; then
      local count
      count=$(find "$target" -maxdepth 1 -name '*.conllu' | wc -l | tr -d ' ')
      echo "  [OK:dev]  $repo ($count .conllu files)"
    else
      echo "  [ERROR]   $repo (failed to clone $url)" >&2
      return 1
    fi
  fi
}

export -f clone_one
export DEST_DIR UPDATE BRANCH

printf '%s\n' "${URLS[@]}" | xargs -P "$JOBS" -I {} bash -c 'clone_one "$@"' _ {}

echo "Done. All treebanks from treebank-list.tsv are ready in $DEST_DIR/"
