import type { HTMLAttributes, ReactNode } from "react";

export interface StatusPillProps extends HTMLAttributes<HTMLSpanElement> {
  children: ReactNode;
  background: string;
  dotColor: string;
}

export function StatusPill({ children, background, dotColor, style, ...rest }: StatusPillProps) {
  return (
    <span className="af-pill" style={{ background, ...(style ?? {}) }} {...rest}>
      <i className="af-pill__dot" style={{ background: dotColor }} />
      {children}
    </span>
  );
}
