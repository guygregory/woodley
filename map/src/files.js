// The web build supplies content hashes. Blender exports, local preview
// renders and tests can use the same source modules without the manifest.
const versions=typeof __MAP_REVS__==='undefined'?{}:__MAP_REVS__;
export const fresh=path=>versions[path]?path+'?v='+versions[path]:path;
