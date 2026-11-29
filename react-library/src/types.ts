import type { ReactNode } from "react";

export type Direction = "tech" | "sci" | "biz" | "edu";

export type EventCardSize = "S" | "M" | "L";

export interface EventTag {
  label: string;
  filled?: boolean;
}

export interface EventCardData {
  id: string;
  direction: Direction;
  size?: EventCardSize;
  imageSrc?: string;
  imageAlt?: string;
  imagePosition?: string;
  icon?: ReactNode;
  flag?: string;
  titlePrimary: string;
  titleSecondary: string;
  tags: EventTag[];
  place: string;
  participation: string;
  dateLines: [string, string?];
  statusLabel: string;
  href: string;
}
