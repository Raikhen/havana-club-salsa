// ─────────────────────────────────────────────────────────────────────────
// Everything the site says lives in this one file.
// Change a time, a price or an announcement here and every page updates.
// ─────────────────────────────────────────────────────────────────────────

export const site = {
  name: 'Havana Club',
  url: 'https://havanaclubsalsa.com',
  tagline: 'Cool, classy parties where friends meet, mingle, and dance!',
  founded: 2004,
  phone: '617-312-5550',
  smsHref: 'sms:+16173125550',
  email: 'Jeff@HavanaClubSalsa.com',
  address: {
    street: '288 Green St',
    area: 'Central Sq, Cambridge',
    full: '288 Green St, Central Sq, Cambridge',
    mapsHref: 'https://www.google.com/maps/search/?api=1&query=288+Green+St%2C+Cambridge%2C+MA+02139',
    mapsEmbed: 'https://www.google.com/maps?q=288+Green+St%2C+Cambridge%2C+MA+02139&z=16&output=embed',
  },
  instagram: 'https://www.instagram.com/havanaclubsalsa/',
  instagramHandle: '@havanaclubsalsa',
  // Optional one-off notice shown in the strip at the top of every page, next to tonight's
  // status — e.g. 'Closed Thursday, November 26 for Thanksgiving'. Leave empty for none.
  announcement: '',
  promises: ['Beginners very welcome', 'No partner required', 'Bring your friends', 'No need to pre-register'],
  policy: 'Please note that the parties have a zero tolerance policy toward bad behavior.',
};

export type Night = {
  slug: string;
  /** 0 = Sunday … 6 = Saturday (JavaScript's getDay) */
  day: number;
  short: string;
  dayName: string;
  /** What is danced, main style first. The night's name is always "<style> <day>s". */
  style: string;
  /** What the part after the lessons is called on this night. */
  after: string;
  title: string;
  /** The shout line under the title */
  kicker: string;
  blurb: string;
  seoTitle: string;
  /** CSS colour token for this night + the text colour that sits on it */
  color: string;
  on: string;
  doors: string;
  /** Two-line summary used in the weekly line-up on the home page */
  lessons: string;
  party: string;
  schedule: { time: string; what: string; note?: string }[];
  /** The same evening as numbers, for the timetable chart (24h clock; 24.5 = 12:30am, 26 = 2am). */
  blocks: { kind: 'lessons' | 'dancing'; start: number; end: number }[];
  prices: { amount: string; label: string }[];
  priceNote?: string;
  age: string;
  bar: string;
  dress: string;
  music: { style: string; pct: number }[];
  notes: string[];
};

export const nights: Night[] = [
  {
    slug: 'mondays',
    style: 'Bachata',
    after: 'Social dance',
    blocks: [{ kind: 'lessons', start: 20.25, end: 21.25 }, { kind: 'dancing', start: 21.25, end: 24.5 }],
    day: 1,
    short: 'Mon',
    dayName: 'Monday',
    title: 'Bachata Mondays',
    kicker: 'Always epic. Join us — and 200+ fun dancers!',
    blurb:
      "Bachata Mondays is Boston's hot spot for dancing on Monday nights featuring bachata (90%) and salsa (10%) dancing, bachata lessons, an amazing venue, and a cozy, welcoming 'house party meets social' atmosphere.",
    seoTitle: 'Bachata Dancing and Lessons in Boston on Mondays with Havana Club',
    color: 'var(--mar)',
    on: 'var(--ink)',
    doors: '8pm',
    lessons: 'Bachata lessons 8:15 – 9:15pm',
    party: 'Bachata social dance 9:15pm – 12:30am',
    schedule: [
      { time: '8:00pm', what: 'Doors open' },
      { time: '8:15 – 9:15pm', what: 'Bachata lessons', note: 'Beginner & Intermediate' },
      { time: '9:15pm – 12:30am', what: 'Bachata social dance' },
    ],
    prices: [
      { amount: '$15', label: 'Lesson + dance' },
      { amount: '$10', label: 'Dance only' },
    ],
    priceNote: 'Admission includes coat check.',
    age: '18+',
    bar: 'Strictly no alcohol',
    dress: 'Smart casual (no work boots etc.)',
    music: [
      { style: 'Bachata', pct: 90 },
      { style: 'Salsa', pct: 10 },
    ],
    notes: ['No partner required', 'Beginners very welcome'],
  },
  {
    slug: 'tuesdays',
    style: 'Salsa & Bachata',
    after: 'Social dance',
    blocks: [{ kind: 'lessons', start: 20.25, end: 21.75 }, { kind: 'dancing', start: 21.75, end: 23.5 }],
    day: 2,
    short: 'Tue',
    dayName: 'Tuesday',
    title: 'Salsa & Bachata Tuesdays',
    kicker: 'Salsa & Bachata Tuesdays rocks! Join us every Tuesday!',
    blurb:
      "Salsa & Bachata Tuesdays is Boston's hot spot for bachata and salsa dancing on Tuesday nights! Featuring bachata and salsa lessons with experienced, fun teachers and a bachata and salsa dance social at an amazing venue in a cozy, welcoming atmosphere.",
    seoTitle: 'Salsa and Bachata Lessons and Dancing in Boston on Tuesdays with Havana Club',
    color: 'var(--rosa)',
    on: 'var(--ink)',
    doors: '8pm',
    lessons: 'Salsa & bachata lessons 8:15 – 9:45pm',
    party: 'Bachata & salsa social 9:45 – 11:30pm',
    schedule: [
      { time: '8:00pm', what: 'Doors open' },
      { time: '8:15 – 9:45pm', what: 'Bachata & salsa lessons', note: 'Beginner & Intermediate' },
      { time: '9:45 – 11:30pm', what: 'Bachata & salsa dance social' },
    ],
    prices: [
      { amount: '$15', label: 'Lessons + social' },
      { amount: '$10', label: 'Just social' },
    ],
    priceNote: 'Cash.',
    age: '18+',
    bar: 'No alcohol',
    dress: 'Smart casual (no work boots etc.)',
    music: [
      { style: 'Bachata', pct: 60 },
      { style: 'Salsa', pct: 40 },
    ],
    notes: ['No partner required', 'Beginners very welcome'],
  },
  {
    slug: 'thursdays',
    style: 'Bachata',
    after: 'Dance party',
    blocks: [{ kind: 'lessons', start: 20.75, end: 21.75 }, { kind: 'dancing', start: 21.75, end: 24.5 }],
    day: 4,
    short: 'Thu',
    dayName: 'Thursday',
    title: 'Bachata Thursdays',
    kicker: 'Every week — a fun night of salsa and bachata goodness!',
    blurb:
      "Bachata Thursdays is Boston's hot spot for dancing on Thursday nights featuring bachata (80%) and salsa (20%) dancing, beginner and intermediate level bachata and salsa lessons, an amazing venue, and a fun night of salsa and bachata goodness!",
    seoTitle: 'Bachata and Salsa Dancing and Lessons in Boston on Thursdays with Havana Club',
    color: 'var(--uva)',
    on: 'var(--paper)',
    doors: '8:30pm',
    lessons: 'Bachata lessons 8:45 – 9:45pm',
    party: 'Bachata dance party 9:45pm – 12:30am',
    schedule: [
      { time: '8:30pm', what: 'Doors open' },
      { time: '8:45 – 9:45pm', what: 'Bachata lessons', note: 'Beginner w. Artem; Intermediate w. Tina' },
      { time: '9:45pm – 12:30am', what: 'Bachata dance party' },
    ],
    prices: [
      { amount: '$15', label: 'Lessons + dance' },
      { amount: '$10', label: 'Dance only' },
    ],
    priceNote: 'Admission includes lessons, party, and coat check.',
    age: '21+',
    bar: 'Beer, wine, mixed drinks, etc. available at the bar',
    dress: 'Smart casual to elegant (no work boots etc.)',
    music: [
      { style: 'Bachata', pct: 80 },
      { style: 'Salsa', pct: 20 },
    ],
    notes: [
      'No partner required',
      'Beginners very welcome',
      'No need to pre-register',
      'Free coat check (please hang or check your coats)',
    ],
  },
  {
    slug: 'fridays',
    style: 'Bachata & Salsa',
    after: 'Dance party',
    blocks: [{ kind: 'lessons', start: 21.25, end: 22.25 }, { kind: 'dancing', start: 22.25, end: 26 }],
    day: 5,
    short: 'Fri',
    dayName: 'Friday',
    title: 'Bachata & Salsa Fridays',
    kicker: 'Rocks hard every week! Join us — and 250+ dancers!',
    blurb:
      "Bachata & Salsa Fridays is Boston's biggest bachata and salsa dance party featuring bachata and salsa lessons and bachata and salsa dancing, an amazing venue filled with 300+ welcoming bachata and salsa dancers, an inexpensive parking garage next door, and public transport on Mass Ave. (Red Line, Buses 1, 64 etc.) one block away!",
    seoTitle: 'Bachata and Salsa Dancing and Lessons in Boston on Fridays with Havana Club',
    color: 'var(--rojo)',
    on: 'var(--paper)',
    doors: '9pm',
    lessons: 'Bachata & salsa lessons 9:15 – 10:15pm',
    party: 'Bachata & salsa dance party 10:15pm – 2am',
    schedule: [
      { time: '9:00pm', what: 'Doors open' },
      { time: '9:15 – 10:15pm', what: 'Bachata & salsa lessons', note: 'Beginner and Intermediate' },
      { time: '10:15pm – 2am', what: 'Bachata & salsa dance party' },
    ],
    prices: [{ amount: '$15', label: 'Lesson, party + coat check' }],
    priceNote: 'Admission is cash; the bar takes cards.',
    age: '21+',
    bar: 'Beer, wine, mixed drinks, etc. available at the bar',
    dress: 'Smart casual to elegant (no ball caps, no work boots, etc.)',
    music: [
      { style: 'Bachata', pct: 70 },
      { style: 'Salsa', pct: 25 },
      { style: 'Merengue & cha cha', pct: 5 },
    ],
    notes: [
      'No partner required',
      'Beginners very welcome',
      'No need to pre-register',
      'Free coat check',
      'The Friday parties (and lessons) are 21+ — no exceptions',
    ],
  },
  {
    slug: 'saturdays',
    style: 'Bachata & Salsa',
    after: 'Dance party',
    blocks: [{ kind: 'lessons', start: 21.25, end: 22.25 }, { kind: 'dancing', start: 22.25, end: 26 }],
    day: 6,
    short: 'Sat',
    dayName: 'Saturday',
    title: 'Bachata & Salsa Saturdays',
    kicker: 'Rocks the house! Each and every week! Join us — and 300+ dancers!',
    blurb:
      "Bachata & Salsa Saturdays is Boston's biggest bachata and salsa dance party on Saturdays featuring bachata and salsa dancing and lessons, an amazing venue filled with 300+ welcoming salsa dancers, an inexpensive parking garage next door, and public transport on Mass Ave. (Red Line, Buses 1, 64 etc.) one block away!",
    seoTitle: 'Salsa and Bachata Dancing and Lessons in Boston on Saturdays with Havana Club',
    color: 'var(--naranja)',
    on: 'var(--ink)',
    doors: '9pm',
    lessons: 'Bachata & salsa lessons 9:15 – 10:15pm',
    party: 'Bachata & salsa dance party 10:15pm – 2am',
    schedule: [
      { time: '9:00pm', what: 'Doors open' },
      { time: '9:15 – 10:15pm', what: 'Bachata & salsa lessons', note: 'Beginner and Intermediate' },
      { time: '10:15pm – 2am', what: 'Bachata & salsa dance party' },
    ],
    prices: [{ amount: '$15', label: 'Lesson, party + coat check' }],
    priceNote: 'Admission is cash; the bar takes cards.',
    age: '21+',
    bar: 'Beer, wine, mixed drinks, etc. available at the bar',
    dress: 'Smart casual to elegant (no work boots, etc.)',
    music: [
      { style: 'Bachata', pct: 70 },
      { style: 'Salsa', pct: 25 },
      { style: 'Merengue & cha cha', pct: 5 },
    ],
    notes: [
      'No partner required',
      'Beginners very welcome',
      'No need to pre-register',
      'Free coat check',
      'The Saturday parties (and lessons) are 21+ — no exceptions',
    ],
  },
  {
    slug: 'sundays',
    style: 'Bachata',
    after: 'Practica',
    blocks: [{ kind: 'lessons', start: 19.25, end: 20.75 }, { kind: 'dancing', start: 20.75, end: 21.75 }],
    day: 0,
    short: 'Sun',
    dayName: 'Sunday',
    title: 'Bachata Sundays',
    kicker: "Boston's Latin Playground. Join us every Sunday!",
    blurb:
      "Bachata Sundays is Boston's Latin Playground for bachata and salsa lessons on Sunday nights featuring an amazing venue, and a cozy, welcoming 'house party meets dance lessons' atmosphere. Tell your friends, bring your friends, and join us every Sunday night!",
    seoTitle: 'Bachata and Salsa Dancing and Lessons in Boston on Sundays with Havana Club',
    color: 'var(--mango)',
    on: 'var(--ink)',
    doors: '7pm',
    lessons: 'Bachata & salsa lessons 7:15 – 8:45pm',
    party: 'Bachata & salsa practica 8:45 – 9:45pm',
    schedule: [
      { time: '7:00pm', what: 'Doors open' },
      { time: '7:15 – 8:45pm', what: 'Bachata & salsa lessons', note: 'Beginner' },
      { time: '8:45 – 9:45pm', what: 'Bachata & salsa practica' },
    ],
    prices: [{ amount: '$15', label: 'Lessons + practica' }],
    priceNote: 'Cash.',
    age: '18+',
    bar: 'No alcohol',
    dress: 'Smart casual (no work boots etc.)',
    music: [
      { style: 'Bachata', pct: 90 },
      { style: 'Salsa', pct: 10 },
    ],
    notes: ['No partner required', 'Beginners very welcome'],
  },
];

/** The order the original site lists the nights in. */
export const originalOrder = ['fridays', 'saturdays', 'sundays', 'mondays', 'tuesdays', 'thursdays'].map(
  (slug) => nights.find((n) => n.slug === slug)!,
);

/** Monday-first order for the weekly line-up. */
export const week = [1, 2, 3, 4, 5, 6, 0].map((d) => ({
  day: d,
  short: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'][d],
  night: nights.find((n) => n.day === d),
}));

export const nye = {
  // Set `show` to false once the party is over.
  show: true,
  edition: '22nd',
  title: "New Year's Eve Bachata & Salsa Party",
  dateLabel: 'Thursday, December 31st',
  // Used for the countdown (doors open, Boston time).
  startsAt: '2026-12-31T21:00:00-05:00',
  headline: 'Celebrate the New Year in style with Havana Club!',
  blurb:
    "Havana Club's annual New Year's Eve Party is always a special treat, featuring: bachata and salsa lessons and dancing, champagne toast, hors d'oeuvres and, of course, Boston's best bachata and salsa music and dancing.",
  crowd: 'Join us — and 250 people',
  schedule: [
    { time: '9:00pm', what: 'Doors open' },
    { time: '9:15 – 10:15pm', what: 'Bachata & salsa lessons' },
    { time: '10:15pm – 2am', what: 'Bachata & salsa dance party' },
  ],
  prices: [
    { amount: '$25', label: 'Reserved in advance, for as long as available' },
    { amount: '$30', label: 'Walk in, if available' },
  ],
  age: '21+',
  includes: 'Full bar. Admission includes lesson, party, coat check, etc.',
  welcome: 'Beginners are very welcome… No partner required… or bring a date… or bring a friend(s)…',
  dress: "Pretty much anything from smart casual to funky casual to simply elegant, but New Year's Eve attire suggested!",
};

export const directions = {
  walking: {
    title: "Walking (from the Red Line's Central stop)",
    body: 'From Mass Ave take a left on Prospect St then a left on Green St. It is a one minute walk.',
  },
  driving: {
    title: 'Driving',
    body: 'Take Storrow or Memorial Drive to River St, then turn right on Mass Ave, turn right on Pearl St, and turn right again on Green St.',
  },
  parking: {
    title: 'Parking',
    body: "There is a large, inexpensive ($2.25/hr, maximum $9/night) parking garage right next door — you can't miss it!",
  },
};

// ── Photos ────────────────────────────────────────────────────────────────
// 121 dance-floor photos and 14 party photos, taken from the slideshows on
// the original site, plus floor-122: the June 12, 2026 post on the club's
// Instagram (the only recent photo there that is not a flyer or a video).
// Files live in /public/photos.

const pad = (n: number) => String(n).padStart(3, '0');
export const floorPhoto = (n: number) => `/photos/floor/floor-${pad(n)}.webp`;
export const floorThumb = (n: number) => `/photos/floor/thumb/floor-${pad(n)}.webp`;
export const partyPhoto = (n: number) => `/photos/party/party-${pad(n)}.webp`;
export const partyThumb = (n: number) => `/photos/party/thumb/party-${pad(n)}.webp`;

export const FLOOR_COUNT = 148;
export const PARTY_COUNT = 14;
export const allFloor = Array.from({ length: FLOOR_COUNT }, (_, i) => i + 1);
export const allParty = Array.from({ length: PARTY_COUNT }, (_, i) => i + 1);

/** Hand-picked openers for the home page deck; the rest follow in a shuffle. */
// 122–148 are from the club's Instagram (2021–2026); the rest are from the old site.
// The Instagram photos open every slideshow, best first.
export const recentPicks = [
  127, 122, 129, 140, 126, 138, 147, 124, 137, 125, 136, 133, 141, 132, 146, 130, 128, 143, 148,
  139, 145, 131, 142, 123, 134, 144, 135,
];
export const heroPicks = [...recentPicks, 113, 10, 74, 40, 96, 32, 117, 29, 69, 107, 17, 89];

/** Each night page gets its own slice of the floor photos. */
export const photosForNight = (index: number) => {
  const mine = allFloor.filter((n) => n % 6 === index);
  // Instagram photos first, in the order of recentPicks; then the old-site ones.
  return [...recentPicks.filter((n) => mine.includes(n)), ...mine.filter((n) => !recentPicks.includes(n))];
};
