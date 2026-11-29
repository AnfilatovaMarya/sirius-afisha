import type { HTMLAttributes, ReactNode } from "react";
import { cx } from "../utils";

export interface TagProps extends HTMLAttributes<HTMLSpanElement> {
  children: ReactNode;
  filled?: boolean;
}

export function Tag({ children, filled, className, ...rest }: TagProps) {
  return (
    <span className={cx("af-tag", filled && "af-tag--filled", className)} {...rest}>
      {children}
    </span>
  );
}
