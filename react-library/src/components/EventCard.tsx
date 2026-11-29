import type { CSSProperties, HTMLAttributes } from "react";
import { directionPalettes } from "../tokens";
import type { EventCardData } from "../types";
import { cx } from "../utils";
import { StatusPill } from "./StatusPill";
import { Tag } from "./Tag";

export interface EventCardProps extends HTMLAttributes<HTMLElement> {
  event: EventCardData;
  showMeta?: boolean;
}

export function EventCard({ event, className, showMeta = true, ...rest }: EventCardProps) {
  const size = event.size ?? "S";
  const palette = directionPalettes[event.direction];
  const row = size === "M" || size === "L";
  const cardStyle = {
    "--af-card-g1": palette.gradientStart,
    "--af-card-g2": palette.gradientEnd,
    "--af-card-g2r": palette.gradientRowEnd,
    "--af-card-fg": palette.textColor,
    "--af-card-bar": palette.barColor,
    "--af-card-rule": palette.rule
  } as CSSProperties;

  return (
    <article
      className={cx("af-card", `af-card--${size}`, row && "af-card--row", className)}
      style={cardStyle}
      {...rest}
    >
      <div className="af-card__media">
        {event.imageSrc ? (
          <div className="af-card__photo">
            <img src={event.imageSrc} alt={event.imageAlt ?? ""} style={{ objectPosition: event.imagePosition }} />
            <i className="af-card__bar-h" />
            <i className="af-card__bar-v" />
          </div>
        ) : (
          <div className="af-card__icon">{event.icon}</div>
        )}
        {event.flag ? <span className="af-card__flag">{event.flag}</span> : null}
      </div>

      <div className="af-card__body">
        <div className="af-card__tags">
          {event.tags.map((tag) => (
            <Tag
              key={`${event.id}-${tag.label}`}
              filled={Boolean(tag.filled)}
              style={{ color: palette.tagBorder, background: tag.filled ? palette.tagBorder : undefined }}
            >
              {tag.label}
            </Tag>
          ))}
        </div>

        <a href={event.href} className="af-card__link">
          <h3 className="af-card__title">
            <b>{event.titlePrimary}</b>
            <span>{event.titleSecondary}</span>
          </h3>
        </a>

        <div className="af-card__meta">
          {showMeta ? (
            <dl className="af-card__pairs">
              <div>
                <dt>Место</dt>
                <dd>{event.place}</dd>
              </div>
              <div>
                <dt>Участие</dt>
                <dd>{event.participation}</dd>
              </div>
            </dl>
          ) : (
            <span />
          )}

          <div className="af-card__date">
            <span>{event.dateLines[0]}</span>
            {event.dateLines[1] ? <span>{event.dateLines[1]}</span> : null}
          </div>
        </div>

        <div className="af-card__foot">
          <StatusPill background={palette.pillBg} dotColor={palette.pillDot}>
            {event.statusLabel}
          </StatusPill>
          <span className="af-card__actions" aria-hidden="true">
            →
          </span>
        </div>
      </div>
    </article>
  );
}
