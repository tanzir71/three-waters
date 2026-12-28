#!/bin/sh
# pack.sh <raw folder> <out folder>   weld and compress every GLB. Needs @gltf-transform/cli
for f in "$1"/*.glb; do n=$(basename "$f" .glb); npx gltf-transform weld "$f" "/tmp/$n-w.glb" >/dev/null 2>&1; npx gltf-transform meshopt "/tmp/$n-w.glb" "$2/$n.glb" --level medium >/dev/null 2>&1; done; cp "$1/sizes.json" "$2/"; ls -la "$2" | awk '{print $5,$9}'
