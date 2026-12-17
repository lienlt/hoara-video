import React, { useId } from "react";

export const viewBox = "0 0 640 420";
const amber = "#E9AC43",
  cyan = "#9DEDE8",
  navy = "#10283F";
const curve = "M285 45 C194 45 120 119 120 210 S194 375 285 375";
const film = "M285 34 C188 34 109 113 109 210 S188 386 285 386";
const unit = (n) => Math.max(0, Math.min(1, n));
const smooth = (x) => unit(x) ** 2 * (3 - 2 * unit(x));
const useLocalId = () => "tear" + useId().replace(/[^a-zA-Z0-9_-]/g, "");

export function Eye2D({ upper_lid_q = 0, show_cutaway = true }) {
  const q = unit(upper_lid_q);
  return (
    <g data-asset="A-EYE-2D">
      <g data-layer="cornea">
        <path
          d={curve + " C408 420 563 351 563 210 C563 69 408 0 285 45Z"}
          fill="#E9F0EA"
        />
        <path
          d="M286 62 A148 148 0 0 0 286 358 C432 397 543 328 543 210 C543 92 432 23 286 62Z"
          fill="#BADCE4"
        />
        <path d={curve} fill="none" stroke="#F9F5E9" strokeWidth="6" />
      </g>
      <g data-layer="iris" opacity={show_cutaway ? 1 : 0}>
        <ellipse
          cx="364"
          cy="210"
          rx="50"
          ry="96"
          fill="#E8F6F4"
          stroke="#7BADB5"
          strokeWidth="5"
        />
        <path
          d="M274 70 Q292 107 288 166 M274 350 Q292 313 288 254"
          stroke="#30657B"
          strokeWidth="23"
          strokeLinecap="round"
          fill="none"
        />
        <path d="M291 168 Q275 210 291 252 L301 252 L301 168Z" fill={navy} />
      </g>
      <g data-layer="upper">
        <path
          d="M285 15 C177 15 90 102 90 210 S177 405 285 405"
          pathLength="1"
          stroke="#ECA989"
          strokeWidth="18"
          strokeDasharray={`${q} 1`}
          fill="none"
        />
        <g transform={`rotate(${-180 * q} 285 210)`}>
          <path
            d="M287 13 Q324 9 365 39 Q329 29 309 44 L281 43Z"
            fill="#ECA989"
            stroke={navy}
            strokeWidth="3"
          />
          <path
            d="M293 17l-19 -10M309 18l-13 -12"
            stroke={navy}
            strokeWidth="4"
            strokeLinecap="round"
          />
        </g>
      </g>
      <g data-layer="lower">
        <path
          d="M301 403Q217 416 170 371Q220 384 249 371L301 374Z"
          fill="#ECA989"
          stroke={navy}
          strokeWidth="3"
        />
      </g>
    </g>
  );
}

// Irregular islands affect only the tear strip. The corneal path never changes.
export function Film2D({ state = "uniform", wipe_progress = 0 }) {
  const id = useLocalId();
  if (!["uniform", "patchy"].includes(state)) throw Error("Unknown film state");
  const patches = [
    [-44, 1.08],
    [0, 0.92],
    [40, 1.12],
  ].map(([angle, size], i) => {
    const t = (90 + angle) / 180;
    const k =
      state === "patchy"
        ? 1 - smooth((unit(wipe_progress) - t + 0.1) / 0.2)
        : 0;
    return (
      <path
        key={i}
        transform={`rotate(${-angle} 285 210) translate(109 210) scale(${size * k})`}
        d="M-15 -22 Q-1 -37 7 -19 Q17 -13 10 4 Q19 30 -4 25 Q-18 16 -10 4 Q-22 -8 -15 -22Z"
      />
    );
  });
  return (
    <g data-asset="A-FILM-2D">
      <defs>
        <mask
          id={id}
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="640"
          height="420"
          maskType="luminance"
        >
          <rect width="640" height="420" fill="white" />
          <g fill="black">{patches}</g>
        </mask>
        <mask
          id={id + "band"}
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="640"
          height="420"
        >
          <path d={film} stroke="white" strokeWidth="15" fill="none" />
        </mask>
      </defs>
      <path
        d={film}
        fill="none"
        stroke={cyan}
        strokeWidth="13"
        mask={`url(#${id})`}
      />
      <g mask={`url(#${id}band)`} fill="none" stroke={amber} strokeWidth="9">
        {patches}
      </g>
    </g>
  );
}

export function EyeFilm({ q, state, wipe }) {
  return (
    <>
      <Eye2D upper_lid_q={q} show_cutaway />
      <Film2D state={state} wipe_progress={wipe} />
    </>
  );
}

// One independent variable. Frames are presentation timing, not biological thresholds.
export function pairProps(mode, b_max_q = 0.7) {
  if (!["closure", "timing"].includes(mode))
    throw Error("Unknown comparison mode");
  const a = { period: 72, maxQ: 1 };
  return [
    a,
    mode === "closure" ? { ...a, maxQ: unit(b_max_q) } : { ...a, period: 180 },
  ];
}
export function blinkState(frame, { period, maxQ }) {
  const t = Math.max(0, frame) % period;
  const closing = smooth(t / 14);
  const q = maxQ * closing * (1 - smooth((t - 14) / 14));
  const wipe = maxQ * closing * (1 - smooth((t - 48) / 24));
  return { q, wipe, state: wipe >= 1 ? "uniform" : "patchy" };
}
export function Dual2D({
  frame,
  mode = "timing",
  b_max_q = 0.7,
  reset_signal = 0,
}) {
  const t = Math.max(0, frame - reset_signal);
  const labels =
    mode === "timing"
      ? ["Chớp thường hơn", "Chớp thưa hơn"]
      : ["Khép kín", "Khép chưa hết"];
  return (
    <g data-asset="A-DUAL-2D">
      {pairProps(mode, b_max_q).map((options, i) => (
        <g key={i} transform={`translate(62 ${355 + 610 * i})`}>
          <rect
            width="956"
            height="580"
            rx="46"
            fill="#193950"
            stroke="#36566A"
            strokeWidth="3"
          />
          <text
            x="478"
            y="87"
            textAnchor="middle"
            fill="#FBF6E9"
            fontSize="52"
            fontWeight="700"
          >
            {labels[i]}
          </text>
          <svg x="118" y="102" width="720" height="460" viewBox={viewBox}>
            <EyeFilm {...blinkState(t, options)} />
          </svg>
        </g>
      ))}
    </g>
  );
}
export const assets = {
  "A-EYE-2D": Eye2D,
  "A-FILM-2D": Film2D,
  "A-DUAL-2D": Dual2D,
};
