import type { EventCardData } from "./types";

export const demoEvents: EventCardData[] = [
  {
    id: "innov",
    direction: "tech",
    size: "L",
    imageSrc: "../img/p5.jpg",
    imageAlt: "Технологический форум",
    imagePosition: "center 35%",
    titlePrimary: "Технологический форум",
    titleSecondary: "«Сириус Инновации»",
    tags: [
      { label: "Форум", filled: true },
      { label: "Офлайн" }
    ],
    place: "Технопарк ИНТЦ",
    participation: "Для всех, бесплатно",
    dateLines: ["10.12", "11.12"],
    statusLabel: "Регистрация до 08.12",
    href: "#"
  },
  {
    id: "lect",
    direction: "sci",
    size: "S",
    imageSrc: "../img/p4.jpg",
    imageAlt: "Лекторий",
    imagePosition: "center 40%",
    titlePrimary: "Лекторий",
    titleSecondary: "Научно-популярный",
    tags: [
      { label: "Лекторий", filled: true },
      { label: "Офлайн" }
    ],
    place: "Парк науки и искусства",
    participation: "Для всех, бесплатно",
    dateLines: ["23.12"],
    statusLabel: "Регистрация скоро",
    href: "#"
  }
];
