import type { Direction } from "./types";

type DirectionPalette = {
  gradientStart: string;
  gradientEnd: string;
  gradientRowEnd: string;
  textColor: string;
  barColor: string;
  tagBorder: string;
  tagFilledText: string;
  pillBg: string;
  pillDot: string;
  rule: string;
};

export const baseTokens = {
  ink: "#423D93",
  deep: "#2B2760",
  line: "#DDD8EB",
  paper: "#FFFFFF"
} as const;

export const directionPalettes: Record<Direction, DirectionPalette> = {
  tech: {
    gradientStart: "#E5E4F6",
    gradientEnd: "#8681D5",
    gradientRowEnd: "#8681D5",
    textColor: "#FFFFFF",
    barColor: "#99C8EE",
    tagBorder: "#FFFFFF",
    tagFilledText: "#423D93",
    pillBg: "#DAFDB1",
    pillDot: "#8FEA20",
    rule: "rgba(255,255,255,.45)"
  },
  sci: {
    gradientStart: "#F8FCFF",
    gradientEnd: "#D2EAFF",
    gradientRowEnd: "#A6D7FF",
    textColor: "#423D93",
    barColor: "#423D93",
    tagBorder: "#423D93",
    tagFilledText: "#FFFFFF",
    pillBg: "#D8FBF9",
    pillDot: "#20EAE0",
    rule: "rgba(66,61,147,.25)"
  },
  biz: {
    gradientStart: "#FCFBFF",
    gradientEnd: "#EDE9FF",
    gradientRowEnd: "#EDE9FF",
    textColor: "#423D93",
    barColor: "#423D93",
    tagBorder: "#423D93",
    tagFilledText: "#FFFFFF",
    pillBg: "#D0CEF3",
    pillDot: "#2C2968",
    rule: "rgba(66,61,147,.25)"
  },
  edu: {
    gradientStart: "#FFF7EE",
    gradientEnd: "#F8E4CB",
    gradientRowEnd: "#FFE9D0",
    textColor: "#423D93",
    barColor: "#423D93",
    tagBorder: "#423D93",
    tagFilledText: "#FFFFFF",
    pillBg: "#FFE2C2",
    pillDot: "#F59B23",
    rule: "rgba(66,61,147,.25)"
  }
};
