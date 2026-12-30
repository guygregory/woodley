#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
blender --background --factory-startup -t 3 --python-exit-code 1 --python tools/blender/build.py
for pack in landmarks streets
do
  node_modules/.bin/gltfpack -i ".terrain-cache/$pack.glb" -o "map/models/$pack.glb" -cc -kn -kv -vp 16 -vtf -v
done
