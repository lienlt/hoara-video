import React from "react";
import { renderToStaticMarkup as render } from "react-dom/server";
import assert from "node:assert/strict";
import { mkdirSync, writeFileSync } from "node:fs";
import {
  Eye2D,
  Film2D,
  Dual2D,
  EyeFilm,
  pairProps,
  blinkState,
  viewBox,
} from "./eye.jsx";
const dir = process.argv[2] || "../out/eye-assets";
mkdirSync(dir, { recursive: true });
const save = (name, child, box = viewBox) => {
  const svg = render(
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox={box}
      fontFamily="Be Vietnam Pro, sans-serif"
    >
      {child}
    </svg>,
  );
  writeFileSync(dir + "/" + name + ".svg", svg);
  return svg;
};
const open = save("A-EYE-2D", <Eye2D />);
assert.equal((open.match(/data-layer=/g) || []).length, 4);
assert.equal(
  open,
  render(
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox={viewBox}
      fontFamily="Be Vietnam Pro, sans-serif"
    >
      <Eye2D upper_lid_q={-1} />
    </svg>,
  ),
);
assert.match(render(<Eye2D upper_lid_q={2} />), /rotate\(-180 /);
assert.match(render(<Eye2D show_cutaway={false} />), /opacity="0"/);
save("A-EYE-2D-closed", <Eye2D upper_lid_q={1} />);
for (const state of ["uniform", "patchy"]) {
  save("A-FILM-2D-" + state, <Film2D state={state} />);
  save("eye-film-" + state, <EyeFilm q={0} state={state} wipe={0} />);
}
for (const mode of ["timing", "closure"]) {
  const [a, b] = pairProps(mode);
  assert.deepEqual(
    Object.keys(a).filter((k) => a[k] !== b[k]),
    [mode === "timing" ? "period" : "maxQ"],
  );
  const frame = mode === "timing" ? 110 : 14;
  const svg = save(
    "A-DUAL-2D-" + mode,
    <Dual2D frame={frame} mode={mode} />,
    "32 325 1016 1250",
  );
  for (const asset of ["A-EYE-2D", "A-FILM-2D"])
    assert.equal(svg.split('data-asset="' + asset + '"').length - 1, 2);
  const ids = [...svg.matchAll(/ id="([^"]+)"/g)].map((x) => x[1]);
  assert.equal(ids.length, 4);
  assert.equal(new Set(ids).size, 4);
  assert.equal(
    render(<Dual2D mode={mode} frame={100} reset_signal={100} />),
    render(<Dual2D mode={mode} frame={0} />),
  );
  assert.equal(blinkState(14, b).q, mode === "closure" ? 0.7 : 1);
  assert.notEqual(blinkState(frame, a).state, blinkState(frame, b).state);
}
console.log("SVG assets and comparison tests passed");
