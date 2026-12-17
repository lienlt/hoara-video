import { Dual2D, EyeFilm, viewBox } from "./eye";
import React from "react";
import {
  AbsoluteFill,
  Composition,
  Img,
  registerRoot,
  staticFile,
  useCurrentFrame,
} from "remotion";
import "@fontsource/be-vietnam-pro/500.css";
import "@fontsource/be-vietnam-pro/700.css";
import "@fontsource/be-vietnam-pro/800.css";

const navy = "#10283F",
  ink = "#10283F",
  paper = "#FBF6E9",
  amber = "#E9AC43",
  teal = "#88D4CE",
  faint = "#A8BECB";
const smooth = (x) => {
  let t = Math.min(1, Math.max(0, x));
  return t * t * (3 - 2 * t);
};
const progress = (f, start, duration) => smooth((f - start) / duration);
const Svg = ({ children }) => (
  <svg
    style={{ position: "absolute", inset: 0 }}
    width="100%"
    height="100%"
    viewBox="0 0 1080 1920"
  >
    {children}
  </svg>
);
const T = ({
  x = 540,
  y,
  size = 48,
  color = paper,
  w = 700,
  align = "middle",
  children,
}) => (
  <text
    x={x}
    y={y}
    fontWeight={w}
    fontSize={size}
    fill={color}
    textAnchor={align}
  >
    {children}
  </text>
);
const eyes = [
  [
    [258, 158, 19, 9, 12],
    [318, 169, 17, 8, 5],
  ],
  [
    [231, 137, 18, 11, 10],
    [296, 149, 19, 11, 11],
  ],
  [
    [244, 134, 19, 9, 14],
    [310, 150, 19, 9, 11],
  ],
  [
    [210, 134, 19, 9, 14],
    [275, 149, 19, 9, 11],
  ],
  [
    [239, 140, 19, 9, 16],
    [305, 158, 19, 9, 13],
  ],
];
export const blink = (frame, centers) =>
  Math.max(
    0,
    ...centers.map((c) => 1 - smooth((Math.abs(frame - c) - 0.5) / 2.5)),
  );
export const Lien = ({ pose, x, y, width, closed }) => (
  <div style={{ position: "absolute", left: x, top: y, width, height: width }}>
    <Img
      src={staticFile("lien/" + pose + ".png")}
      style={{ width: "100%", height: "100%" }}
    />
    <svg
      viewBox="0 0 512 512"
      style={{ position: "absolute", inset: 0, width: "100%" }}
    >
      {closed > 0 &&
        eyes[pose].map(([cx, cy, rx, ry, angle], i) => {
          const h = -ry + closed * 2 * ry;
          return (
            <g key={i} transform={`translate(${cx} ${cy}) rotate(${angle})`}>
              <path
                d={`M${-rx} ${-ry} Q0 ${-ry - 5} ${rx} ${-ry} V${h} Q0 ${h + 4} ${-rx} ${h}Z`}
                fill="#FBC5AC"
              />
              <path
                d={`M${-rx} ${h - 2} Q0 ${h + 2} ${rx} ${h - 2}`}
                stroke="#432439"
                strokeWidth="2.3"
                strokeLinecap="round"
                fill="none"
              />
            </g>
          );
        })}
    </svg>
  </div>
);
export const W02 = () => (
  <Svg>
    <rect width="1080" height="1920" fill={paper} />
    <path d="M0 740H1080V1920H0Z" fill="#D8E6E0" />
    <path d="M0 740H1080" stroke="#BBCFC9" strokeWidth="8" />
    <g stroke="#A2BCBD" strokeWidth="15">
      <rect x="-115" y="574" width="431" height="679" rx="29" fill="#C3E1E8" />
      <path d="M101 574v677M0 875h316" />
    </g>
    <path d="M0 1132l124-151 57 62 129-126v327H0" fill="#92B5B2" />
    <path d="M0 1260h358" stroke="#789B9D" strokeWidth="30" />
    <path d="M850 501v82" stroke={ink} strokeWidth="7" />
    <circle cx="850" cy="691" r="58" fill={amber} />
    <path d="M705 687a145 125 0 0 1 290 0Z" fill={navy} />
    <path
      d="M919 1485q8-200 123-374M946 1334q-97-89-65-202 71 60 65 202M965 1280q-24-147 92-231 28 132-92 231M930 1432q50-166 155-153-16 139-155 153"
      fill="#547F76"
      stroke="#547F76"
      strokeWidth="10"
    />
    <path d="M853 1430h179l-31 174H884Z" fill="#DAAC8A" />
  </Svg>
);
const Home = ({ f, end }) => {
  const pose = end ? 4 : f < 40 ? 0 : f < 72 ? 1 : 2;
  return (
    <>
      <W02 />
      <Lien
        pose={pose}
        x={-30}
        y={532}
        width={1140}
        closed={blink(f, [24, 58, 92, 412, 459])}
      />
      <Svg>
        <rect width="1080" height="324" y="1596" fill={navy} />
        <T y={312} size={83} w={800} color={navy}>
          {end ? "HÓA RA…" : "Nãy giờ bạn có"}
        </T>
        <T y={425} size={88} w={800} color={navy}>
          {end ? "Chớp để làm ẩm!" : "chớp mắt không?"}
        </T>
        <T y={1720} size={45} color={amber}>
          {end
            ? "Mỗi cái chớp dàn lại nước mắt."
            : pose === 0
              ? "Thử để ý khi lướt máy."
              : pose === 1
                ? "Ơ, mình cũng quên!"
                : "Nhìn kỹ một lần chớp…"}
        </T>
        <T y={1805} size={39} w={500}>
          {end
            ? "Khô mắt có thể do nhiều nguyên nhân."
            : "Mắt bạn vừa thay đổi điều gì?"}
        </T>
      </Svg>
    </>
  );
};
export const W04 = ({ f }) => {
  const wipe = progress(f, 143, 28);
  const q = wipe * (1 - progress(f, 171, 23));
  return (
    <>
      <Svg>
        <rect width="1080" height="1920" fill={navy} />
        <T y={260} size={76} w={800}>
          Một lớp nước mỏng
        </T>
        <T y={349} size={43} color={teal}>
          phủ lên bề mặt mắt
        </T>
        <svg x="8" y="563" width="1064" height="698" viewBox={viewBox}>
          <EyeFilm
            q={q}
            state={wipe === 1 ? "uniform" : "patchy"}
            wipe={wipe}
          />
        </svg>
        <g stroke={paper} strokeWidth="4" fill="none">
          <path d="M70 515H255L312 702" />
          <path d="M86 1340H268L317 1129" />
        </g>
        <circle cx="312" cy="702" r="10" fill={teal} />
        <circle cx="317" cy="1129" r="10" fill={paper} />
        <T x={68} y={488} size={42} align="start" color={teal}>
          Màng nước mắt
        </T>
        <T x={84} y={1400} size={42} align="start">
          Giác mạc
        </T>
        <T x={64} y={1640} size={46} align="start" color={amber}>
          Mỗi lần chớp,
        </T>
        <T x={64} y={1714} size={40} align="start">
          mí mắt dàn lại
        </T>
        <T x={64} y={1775} size={40} align="start">
          lớp nước mắt.
        </T>
      </Svg>
      <Lien pose={3} width={478} x={566} y={1456} closed={blink(f, [191])} />
    </>
  );
};
export const ADual = ({ f, mode }) => {
  const timing = mode === "timing";
  return (
    <Svg>
      <rect width="1080" height="1920" fill={navy} />
      <T y={177} size={68} w={800}>
        {timing ? "Nếu chớp ít hơn?" : "Nếu mí chưa khép kín?"}
      </T>
      <T y={262} size={40} color={teal}>
        {timing
          ? "Cùng độ khép, khác nhịp chớp"
          : "Cùng nhịp chớp, khác độ khép"}
      </T>
      <Dual2D frame={f} reset_signal={216} mode={mode} />
      <T y={1710} size={48} color={amber}>
        {timing ? "Giữa hai lần chớp," : "Khi mí chưa khép hết,"}
      </T>
      <T y={1790} size={42} w={500}>
        {timing
          ? "màng nước mắt có thể phủ không đều."
          : "một vùng có thể chưa được phủ đều."}
      </T>
    </Svg>
  );
};
export function Editorial({ mode = "timing" }) {
  const f = useCurrentFrame(),
    r = 61 + 1900 * progress(f, 101, 22);
  return (
    <AbsoluteFill style={{ background: navy, fontFamily: "Be Vietnam Pro" }}>
      {f < 123 && <Home f={f} />}
      {f >= 101 && f < 216 && (
        <>
          <Svg>
            <defs>
              <clipPath id="lens" clipPathUnits="userSpaceOnUse">
                <circle cx="533" cy="858" r={r} />
              </clipPath>
            </defs>
          </Svg>
          <AbsoluteFill style={{ clipPath: "url(#lens)" }}>
            <W04 f={f} />
          </AbsoluteFill>
          <Svg>
            <circle
              cx="533"
              cy="858"
              r={r}
              fill="none"
              stroke={amber}
              strokeWidth="9"
            />
          </Svg>
        </>
      )}
      {f >= 216 && f < 372 && <ADual f={f} mode={mode} />}
      {f >= 372 && <Home f={f} end />}
    </AbsoluteFill>
  );
}
const Root = () => (
  <Composition
    id="LienEditorial"
    component={Editorial}
    width={1080}
    height={1920}
    fps={24}
    durationInFrames={480}
  />
);
registerRoot(Root);
