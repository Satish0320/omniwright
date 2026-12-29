---
name: three-scene
description: How to build 3D scenes for the web with Three.js: setup, camera, light, materials, scroll and pointer control, cleanup and speed. Use for any 3D on a website.
---

# 3D scenes with Three.js

Checked with release 0.188, December 2026. Names change between releases, so read the version in `package.json` and the migration guide. Official: https://threejs.org/docs and https://threejs.org/manual

`examples/scene.html` in this skill is a working scene with scroll, pointer, resize, quality levels, reduced motion and cleanup.

## Which renderer

| | Use |
|---|---|
| `WebGLRenderer` from `three` | The safe normal choice. Large number of examples |
| `WebGPURenderer` from `three/webgpu` | New projects with many particles or own effects. Uses WebGL 2 by itself where WebGPU is missing. Start with `await renderer.init()` |

Do not mix: own GLSL shaders (`ShaderMaterial`, `onBeforeCompile`) and the old `EffectComposer` do not work in `WebGPURenderer`. Effects there are written with TSL.

## Setup that avoids the usual trouble

```js
import * as THREE from 'three';
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, 1.75));
renderer.toneMapping = THREE.ACESFilmicToneMapping;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 60);

new ResizeObserver(([e]) => {
  const { width, height } = e.contentRect;
  renderer.setSize(width, height, false);
  camera.aspect = width / height;
  camera.updateProjectionMatrix();
  dirty = true;
}).observe(canvas.parentElement);

renderer.setAnimationLoop((now) => { /* update, then render if needed */ });
```

- Camera angle 25 to 40 looks like a product photo. 75 looks like a game.
- `near` as large and `far` as small as possible, or surfaces flicker.
- One unit is one metre. Then light and physics make sense.
- On tall phone screens move the camera back or change the angle, or the object is cut off.

## Light and material

- **Most of the good look comes from an environment map.** Use `RoomEnvironment` with `PMREMGenerator`, or a small HDR file (1K is enough). Then one main light for direction and one soft shadow.
- `MeshStandardMaterial` for most things. `MeshPhysicalMaterial` with `transmission` (glass) draws the scene again: one or two objects at most.
- Colour textures need `texture.colorSpace = THREE.SRGBColorSpace`. Normal, roughness and metal textures must not have it. Washed-out or too dark colours are usually this.
- Bake light into textures when nothing moves. It looks better and costs almost nothing.
- Shadow: one light, map 1024 to 2048, and a tight shadow camera. For a single object a soft picture under it is enough.

## Movement

- Use time, not frames: the time the loop gives you, or `THREE.Timer` (`Clock` is outdated), step limited to 0.05 s.
- Scroll gives a goal, and the value follows softly. Camera on a curve: `CatmullRomCurve3.getPointAt(p)`, looking at a second curve.
- Models with their own animation: `AnimationMixer`, and `update(seconds)` in each frame.
- Create no new objects inside the loop. Reuse vectors.

## Speed

| Cost | Goal on phones |
|---|---|
| Draw calls (`renderer.info.render.calls`) | under about 100 |
| Triangles | under about 200,000 |
| Pixel ratio | 1 to 1.75 |
| Texture memory | under about 100 MB |

Many equal things: `InstancedMesh` or `BatchedMesh`. Join parts that never move. Pixels cost more than triangles: large see-through areas and full-screen effects are the usual problem on phones.

## Clean up

Three.js does not free graphics memory by itself. When a scene leaves: stop the loop, `dispose()` geometries, materials, textures, render targets and the renderer, disconnect observers. Listen for `webglcontextlost`, call `preventDefault()`, and rebuild or show the still picture.

## For everyone

The canvas is `aria-hidden` when the page text says the same, or has a short description. Anything that can be done in 3D also has a normal button. Orbit controls must not catch scrolling: on touch screens turn off zoom, and keep `touch-action: pan-y`.

## Check

`omni-motion-check`, `renderer.info` before and after ten page changes, phone, no WebGL (start Chrome with `--disable-3d-apis`), reduced motion.
