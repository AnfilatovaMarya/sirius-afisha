import type { AnchorHTMLAttributes, ButtonHTMLAttributes, ReactNode } from "react";
import { cx } from "../utils";

type SharedProps = {
  children: ReactNode;
  filled?: boolean;
  className?: string;
};

type ButtonAsButtonProps = SharedProps &
  ButtonHTMLAttributes<HTMLButtonElement> & {
    href?: undefined;
  };

type ButtonAsAnchorProps = SharedProps &
  AnchorHTMLAttributes<HTMLAnchorElement> & {
    href: string;
  };

export type ButtonProps = ButtonAsButtonProps | ButtonAsAnchorProps;

export function Button(props: ButtonProps) {
  const className = cx("af-btn", props.filled && "af-btn--fill", props.className);

  if ("href" in props && props.href) {
    const { children, filled: _filled, className: _className, href, ...rest } = props as ButtonAsAnchorProps;
    return (
      <a className={className} href={href} {...rest}>
        {children}
      </a>
    );
  }

  const { children, filled: _filled, className: _className, type = "button", ...rest } = props as ButtonAsButtonProps;
  return (
    <button className={className} type={type} {...rest}>
      {children}
    </button>
  );
}
