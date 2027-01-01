#!/bin/bash
# Makes the two STL files for every label in labels.txt (or in the file you pass).
cd "$(dirname "$0")" || exit 1
list="${1:-labels.txt}"
mkdir -p out

trim() { local s="$1"; s="${s#"${s%%[![:space:]]*}"}"; printf '%s' "${s%"${s##*[![:space:]]}"}"; }
quote() { local s; s="$(trim "$1")"; s="${s//\\/\\\\}"; printf '"%s"' "${s//\"/\\\"}"; }

while IFS='|' read -r name l1 v1 l2 v2 cap width || [ -n "$name" ]; do
    name="$(trim "$name")"
    [[ -z "$name" || "$name" == \#* ]] && continue
    cap="$(trim "$cap")"
    width="$(trim "$width")"
    for part in plate letters; do
        suffix=""; [ "$part" = letters ] && suffix=" LETTERS"
        file="out/27.1 NB LABELS ${name}${suffix}.stl"
        echo "$file"
        openscad -o "$file" -D "part=\"$part\"" -D "cap_height=${cap:-0}" -D "grid_units=${width:-6}" \
            -D "line1=$(quote "$l1")" -D "value1=$(quote "$v1")" \
            -D "line2=$(quote "$l2")" -D "value2=$(quote "$v2")" \
            label.scad </dev/null 2>out/log.txt || { cat out/log.txt; exit 1; }
        grep ECHO out/log.txt
    done
done < "$list"
rm -f out/log.txt

# Bundle the same labels into a Bambu Studio project.
names=()
while IFS="|" read -r name _ || [ -n "$name" ]; do
    name="$(trim "$name")"
    [[ -z "$name" || "$name" == \#* ]] || names+=("$name")
done < "$list"
./make3mf.py "${names[@]}"
