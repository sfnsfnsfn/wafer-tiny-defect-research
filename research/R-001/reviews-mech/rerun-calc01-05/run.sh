#!/usr/bin/env bash
# 重跑 research/R-001/assessment_calc/calc_01_synthetic.py 与 calc_05_s_floor.py，
# 输出写到临时目录，与仓库内已有输出逐字节比较。不修改仓库内任何文件。
# 用法（在仓库根目录）：bash research/R-001/reviews-mech/rerun-calc01-05/run.sh
set -u
ROOT=$(git rev-parse --show-toplevel)
SRC="$ROOT/research/R-001/assessment_calc"
HERE="$ROOT/research/R-001/reviews-mech/rerun-calc01-05"
WORK=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1
env_info() {
  echo "# 提交: $(git -C "$ROOT" rev-parse HEAD)"
  echo "# 时间: $(date '+%Y-%m-%d %H:%M:%S %z')"
  echo "# $(python3 -c 'import sys,numpy,scipy;print("Python",sys.version.split()[0],"| numpy",numpy.__version__,"| scipy",scipy.__version__)')"
  echo "# 平台: $(uname -sm)；CPU 数: $(nproc)"
  echo "# 工作目录（临时）: 输出写入临时目录，脚本按仓库内路径调用"
}
run_one() {  # $1=日志名 $2=脚本 $3...=输出文件
  local log="$HERE/$1"; local script="$2"; shift 2
  {
    env_info
    echo "# 命令: (cd <临时目录> && python3 research/R-001/assessment_calc/$script)"
    echo "## 脚本标准输出与标准错误"
    local t0=$(date +%s)
    (cd "$WORK" && python3 "$SRC/$script") 2>&1
    echo "## 退出码: $?；用时 $(( $(date +%s) - t0 )) s"
    echo "## 与仓库内已有输出逐字节比较"
    for f in "$@"; do
      a=$(sha256sum "$WORK/$f" | cut -d' ' -f1); b=$(sha256sum "$SRC/$f" | cut -d' ' -f1)
      if cmp -s "$WORK/$f" "$SRC/$f"; then r="逐字节相同"; else r="不同"; fi
      echo "$f: $r（重跑 sha256 $a；仓库 sha256 $b；重跑 $(wc -c < "$WORK/$f") 字节）"
      if [ "$r" = "不同" ] && [ "${f##*.}" = "json" ]; then
        python3 - "$WORK/$f" "$SRC/$f" <<'PY'
import json, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
same_keys = set(a) == set(b)
diff_vals = sum(1 for k in a if k in b and a[k] != b[k])
order_pos = sum(1 for x, y in zip(a, b) if x != y)
print(f"  逐键比较: 键数 重跑 {len(a)} / 仓库 {len(b)}；键集合相同 {same_keys}；"
      f"取值（float 精确比较）不同的键 {diff_vals}；键顺序不同的位置 {order_pos}")
canon = lambda d: json.dumps(d, sort_keys=True, ensure_ascii=False)
print(f"  按键排序后序列化是否相同: {canon(a) == canon(b)}")
PY
      fi
    done
  } > "$log"
}
run_one calc_05.rerun.log calc_05_s_floor.py calc_05_s_floor.out.txt
run_one calc_01.rerun.log calc_01_synthetic.py calc_01_synthetic.out.txt calc_01_synthetic.json
# 下游核对：草稿引用的 calc_01 数字经 calc_03_summary.py 汇总，用重跑的 json 再生成一次并比较
{
  echo "## 下游核对：用重跑的 calc_01_synthetic.json 运行 calc_03_summary.py"
  echo "# 命令: (cd <临时目录> && python3 research/R-001/assessment_calc/calc_03_summary.py)"
  (cd "$WORK" && python3 "$SRC/calc_03_summary.py") 2>&1
  echo "## 退出码: $?"
  f=calc_03_summary.out.txt
  if cmp -s "$WORK/$f" "$SRC/$f"; then r="逐字节相同"; else r="不同"; fi
  echo "$f: $r（重跑 sha256 $(sha256sum "$WORK/$f" | cut -d' ' -f1)；仓库 sha256 $(sha256sum "$SRC/$f" | cut -d' ' -f1)）"
} >> "$HERE/calc_01.rerun.log"
rm -rf "$WORK"
