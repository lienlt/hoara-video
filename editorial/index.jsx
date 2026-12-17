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
const Brand = ({ step, dark = false }) => (
  <g>
    <circle
      cx="82"
      cy="102"
      r="19"
      fill="none"
      stroke={amber}
      strokeWidth="10"
    />
    <path
      d="M95 115l17 17"
      stroke={amber}
      strokeWidth="10"
      strokeLinecap="round"
    />
    <T
      x={134}
      y={116}
      size={42}
      w={800}
      align="start"
      color={dark ? navy : paper}
    >
      HÓA RA
    </T>
    <T x={1012} y={114} size={31} align="end" color={dark ? navy : faint}>
      {step}
    </T>
  </g>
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
        <Brand step={end ? "04   /   TRỞ LẠI" : "01   /   TỰ KIỂM TRA"} dark />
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
const Layer = ({ x, y, spread = 1 }) => (
  <g transform={`translate(${x} ${y})`}>
    <path d="M0 0Q-47 144 0 288L65 288Q18 144 65 0Z" fill="#EEE2CD" />
    <path
      d="M-9 0Q-56 144-9 288"
      fill="none"
      stroke={teal}
      strokeWidth="14"
      strokeDasharray={`${64 + spread * 245} ${34 * (1 - spread)}`}
      strokeLinecap="round"
    />
  </g>
);
export const W04 = ({ f }) => {
  const sweep = progress(f, 150, 34);
  return (
    <>
      <Svg>
        <rect width="1080" height="1920" fill={navy} />
        <Brand step="02   /   CƠ CHẾ" />
        <T y={295} size={76} w={800}>
          Một lớp nước mỏng
        </T>
        <T y={385} color={teal} size={43}>
          Mặt cắt bề mặt mắt
        </T>
        <g transform="translate(98 514)">
          <path
            d="M898 0C438 0 421 160 336 256Q137 450 336 644C421 740 438 900 898 900Z"
            fill="#E2EBE4"
          />
          <path
            d="M898 66C502 64 476 195 390 299Q236 450 390 601C476 705 502 836 898 834Z"
            fill="#B6D9DD"
          />
          <ellipse
            cx="606"
            cy="450"
            rx="101"
            ry="191"
            fill="#E6F2EC"
            stroke="#79AEB8"
            strokeWidth="10"
          />
          <path
            d="M476 214L478 376M476 522L478 688"
            stroke="#396676"
            strokeWidth="41"
            strokeLinecap="round"
          />
          <path
            id="film"
            d="M336 235Q115 450 336 665"
            pathLength="1"
            fill="none"
          />
          <use
            href="#film"
            stroke={teal}
            strokeWidth="20"
            strokeDasharray={`${0.21 + 0.79 * sweep} ${0.046 * (1 - sweep)}`}
          />
          <circle
            cx={336 - 442 * sweep * (1 - sweep)}
            cy={235 + 430 * sweep}
            r="22"
            fill={amber}
          />
          <path
            d="M-25 290h149l115 100"
            stroke={paper}
            strokeWidth="4"
            fill="none"
          />
          <T x={-36} y={256} size={32} align="start">
            Màng nước mắt
          </T>
          <T x={484} y={799} size={36} color={ink} align="start">
            Giác mạc
          </T>
          <path
            d="M469 786H361L277 608"
            stroke={ink}
            strokeWidth="4"
            fill="none"
          />
        </g>
        <T y={1460} size={28} color={faint}>
          Minh họa giản lược · Không theo tỷ lệ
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
export const AUiCtrl = ({ u }) => (
  <g transform="translate(340 1400)">
    <rect
      width="400"
      height="130"
      rx="65"
      fill="#213F56"
      stroke={teal}
      strokeWidth="3"
    />
    <rect x={8 + 200 * u} y="8" width="184" height="114" rx="57" fill={amber} />
    {["A", "B"].map((v, i) => (
      <T
        key={v}
        x={100 + 200 * i}
        y={85}
        size={55}
        color={i === Math.round(u) ? navy : paper}
      >
        {v}
      </T>
    ))}
  </g>
);
export const ADual = ({ f }) => {
  const u = progress(f, 287, 15);
  return (
    <Svg>
      <rect width="1080" height="1920" fill={navy} />
      <Brand step="03   /   ĐỐI CHỨNG" />
      <T y={300} size={75} w={800}>
        Cùng một đôi mắt
      </T>
      <T y={388} size={39} color={teal}>
        Chỉ đổi thời gian giữa hai lần chớp
      </T>
      {[0, 1].map((i) => (
        <g key={i} transform={`translate(${56 + 500 * i} 520)`}>
          <rect
            width="468"
            height="726"
            rx="45"
            fill="#19374E"
            stroke={i === Math.round(u) ? amber : "#375268"}
            strokeWidth="7"
          />
          <T
            x={234}
            y={121}
            size={76}
            color={i === Math.round(u) ? amber : paper}
          >
            {i ? "B" : "A"}
          </T>
          <T x={234} y={208} size={44}>
            {i ? "Lâu chưa chớp" : "Vừa chớp"}
          </T>
          <g transform="translate(273 300) scale(-2.5 1)">
            <Layer x={0} y={0} spread={i ? 0 : 1} />
          </g>
          <T x={234} y={670} size={35} color={teal}>
            {i ? "Có thể đứt quãng" : "Màng nước trải đều"}
          </T>
        </g>
      ))}
      <AUiCtrl u={u} />
      <T y={1688} size={47} color={amber}>
        {u < 0.5 ? "Mí mắt vừa quét qua." : "Nếu khoảng nghỉ dài hơn…"}
      </T>
      <T y={1770} size={39} w={500}>
        {u < 0.5
          ? "Lớp nước mắt được dàn lại."
          : "Một số vùng có thể bắt đầu khô."}
      </T>
    </Svg>
  );
};
export function Editorial() {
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
      {f >= 216 && f < 372 && <ADual f={f} />}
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
