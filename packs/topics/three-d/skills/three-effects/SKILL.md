---
name: three-effects
description: How to add particles, own shaders, after-effects, physics and AR to Three.js scenes, and keep them fast. Use when a scene needs a special look that normal materials can not give.
---

# Effects, shaders and particles

First ask whether light, a better material or a baked picture gives the same look. Usually yes, for much less.

## Shaders, which language

| | Use |
|---|---|
| **TSL** (`three/tsl`) | With `WebGPURenderer`. One text works in WebGPU and WebGL 2. The future of Three.js |
| **GLSL** (`ShaderMaterial`) | With `WebGLRenderer`. Most examples on the web |
| `onBeforeCompile` | A small change of a normal material. Can break with every release, so keep the version fixed |

```js
import * as THREE from 'three/webgpu';
import { color, mix, positionLocal, sin, time, uniform } from 'three/tsl';
const heat = uniform(0);
const m = new THREE.MeshStandardNodeMaterial();
m.colorNode = mix(color('#1b2a41'), color('#ff8a3d'), heat);
m.positionNode = positionLocal.add(sin(time.add(positionLocal.y.mul(4))).mul(0.03));
```

Habits: calculate in the vertex part when possible, use `mediump` for phones, replace `if` with `mix` and `step`, no loops with changing length, a noise texture instead of heavy noise functions. Test on a phone early: some errors appear only there.

## Particles

- `Points` with one buffer up to about 50,000. Move them in the shader with a time value, not in JavaScript.
- `InstancedMesh` when each one is a small object.
- Millions, or particles that react to each other: compute shaders in WebGPU, with a smaller version for WebGL.
- See-through particles that cover the screen are expensive. Fewer, smaller, `depthWrite: false`.

## After-effects

Each one draws the whole screen again. Phones: none or one. Bloom only for things that really glow. Do not stack bloom, blur, grain and colour split because they are easy. Grain can also be a CSS picture.

`WebGLRenderer`: `EffectComposer` from `three/addons`, ending with `OutputPass`, or the colours are wrong. `WebGPURenderer`: its own node-based effects with `RenderPipeline` (called `PostProcessing` in older releases).

## Water, cloth, smoke, glass

A trick is enough in most scenes: moving normal textures for water, a baked animation for cloth, a few soft pictures for smoke, an environment map for glass. A real simulation is the special moment of a page, not a detail.

## Physics

Rapier (`@dimforge/rapier3d-compat`) is fast and free. Fixed time steps, simple shapes for collisions, sleeping bodies. Load it only when that part comes.

## AR and VR

WebXR works in several browsers on Android and headsets. On iPhones a link with `rel="ar"` to a `.usdz` file opens Apple's viewer. `<model-viewer>` covers both for a product. Always a normal picture too.

## Check

Turn each effect off and on, and compare frame time and look. If nobody sees the difference, remove it. Compile before the first use (`compileAsync`). Test a lost context.
