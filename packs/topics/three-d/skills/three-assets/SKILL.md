---
name: three-assets
description: How to get 3D models, textures and light files onto a website in a small size: Blender export, glTF, compression, checks and licences. Use when a model must be made, bought, shrunk or loaded.
---

# 3D models and textures

## Where models come from

| Way | Good for | Tell the user |
|---|---|---|
| Shapes made in code | Abstract, geometric ideas | Free, tiny, own |
| An artist | Products, characters, brand worlds | Cost and time |
| Bought or free model | Common objects | Read the licence: use on websites, credit, changes allowed |
| Made by an AI model | First sketches | Check the terms. The mesh is often untidy |

Never use a model of a brand's product or a known character without permission. Write source and licence in the project's notes.

## What to ask for

glTF binary (`.glb`), real size in metres, front facing the camera, pivot in a useful place, clear names, one material for each look, modifiers applied, no hidden parts, textures as squares of 1024 or 2048. Name moving parts, because code finds them by name.

From Blender: File, Export, glTF 2.0. Tick "Apply Modifiers". Blender's own node materials are not exported, only the Principled BSDF values and pictures. Bake the rest.

## Make it small

`npx @gltf-transform/cli` does it all. It is an outside package, so it needs the user's yes the first time.

```
gltf-transform inspect model.glb
gltf-transform optimize model.glb small.glb --compress meshopt --texture-compress webp --texture-size 1024
```

| Part | Method |
|---|---|
| Shape | Fewer triangles first, then `meshopt` or `draco` |
| Textures, download size | WebP or AVIF |
| Textures, graphics memory | KTX2. A 2048 picture needs about 21 MB of graphics memory, whatever its file size. KTX2 needs far less |

Goals: one main model under 1 to 2 MB, everything for the first scene under 3 MB. Compare the small one with the original, in the page, from close: gaps, broken normals, blurred text.

## Load it

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
const { scene: model, animations } = await loader.loadAsync('/models/small.glb');
```

- Draco needs `DRACOLoader` and KTX2 needs `KTX2Loader`, both with their decoder files on **your own** server, in the same version as three.
- Show the page before the model arrives. A simple shape or a still picture stands in its place.
- Cache with a hash in the file name.
- A model from a user is untrusted: limit the size, and never load addresses that are written inside it.

## Check

Size in the network panel, triangles, draw calls and textures in `renderer.info`, look on a phone, loading on a slow connection, and what happens when the file is missing.
