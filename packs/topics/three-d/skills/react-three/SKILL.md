---
name: react-three
description: How to build Three.js scenes in React with React Three Fiber and drei without needless re-renders, server errors or leaks. Use when a React or Next.js project shows 3D.
---

# React Three Fiber

Version 9 is for React 19, version 8 for React 18. Official: https://r3f.docs.pmnd.rs and https://drei.docs.pmnd.rs. All rules of `omni-three-scene` apply.

## The most important rule

**Never set React state in every frame.** Change objects through refs.

```jsx
function Box() {
  const ref = useRef();
  useFrame((state, delta) => {
    ref.current.rotation.y += Math.min(delta, 0.05);
  });
  return <mesh ref={ref}><boxGeometry /><meshStandardMaterial /></mesh>;
}
```

- Values that change often (scroll, pointer) live in a ref or a small store that is read inside `useFrame`, not in props.
- Create geometries, materials and vectors once with `useMemo` or outside the component.
- Share materials. Ten equal `<meshStandardMaterial>` are ten materials.

## Next.js

The scene needs the browser: file with `"use client"`, loaded with `dynamic(() => import('./Scene'), { ssr: false })` from a client component. The page text stays in server components, so it is there at once. Three.js then loads only on pages that use it.

## Canvas

```jsx
<Canvas dpr={[1, 1.75]} frameloop="demand" camera={{ fov: 35, position: [0, 0, 6] }} fallback={<img src="/still.avif" alt="" />}>
  <Suspense fallback={null}><Scene /></Suspense>
</Canvas>
```

- `frameloop="demand"` draws only when something changes. Call `invalidate()` when you change things through refs. Use `"always"` only while something really moves.
- The canvas fills its parent, so the parent needs a height.
- An error boundary around the canvas shows the still picture when loading or WebGL fails.

## Helpers from drei

`useGLTF` (with `useGLTF.preload`), `Environment`, `ContactShadows`, `Instances`, `ScrollControls`, `AdaptiveDpr`, `PerformanceMonitor`, `Html` (few, because each one is real page content). Take single helpers, not all.

`npx gltfjsx model.glb` turns a model into a component, so parts can be changed by name.

## Traps

- Objects from `useGLTF` are shared and cached. To show a model twice, clone it (`<Clone>`).
- `<primitive object={x}>` is not freed automatically.
- Conditional mounting of heavy parts compiles shaders again. Hide with `visible` instead.
- React Strict Mode runs effects twice in development. Cleanup must be right.
- Physics: `@react-three/rapier`. Effects: `@react-three/postprocessing`, only for the WebGL renderer.

## Check

React's profiler: no renders while the scene moves. `renderer.info` stays the same after mounting and unmounting ten times. A production build, on a phone.
