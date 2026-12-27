export type PillarKey = 'homelab' | 'retro' | 'flight' | 'community';

export interface PillarMeta {
  label: string;
  shortLabel: string;
  color: string;
  description: string;
}

export const PILLARS: Record<PillarKey, PillarMeta> = {
  homelab: {
    label: 'Homelab & Code',
    shortLabel: 'Homelab',
    color: '#0F766E',
    description: 'Proxmox, TrueNAS, Home Assistant, Obsidian, and small scripts.',
  },
  retro: {
    label: 'Retro & Builds',
    shortLabel: 'Retro & Builds',
    color: '#C2610C',
    description: 'RomM, cheap handhelds, arcade projects, and shed builds.',
  },
  flight: {
    label: 'RC Flight',
    shortLabel: 'RC Flight',
    color: '#0369A1',
    description: 'Fingal MFC, maiden flights, model aircraft, and getting outdoors.',
  },
  community: {
    label: 'Community',
    shortLabel: 'Community',
    color: '#BE123C',
    description: 'Navan Dragons softball, dodgeball, and Friday night pub bingo tools.',
  },
};

export const SITE = {
  name: 'lickylips',
  title: 'lickylips: Show your workings. Build useful things.',
  description:
    'Notes from tinkering with a home server, reviving retro handhelds, flying RC planes, and building small web apps straight from the shed.',
  author: "Seán O'Brien",
  url: 'https://lickylips.me',
  ogImage: '/images/og-social-card-1200x630.png',
  email: 'hello@lickylips.me',
  youtube: 'https://www.youtube.com/@lickylips',
  github: 'https://github.com/lickylips',
  giscus: {
    repo: 'lickylips/lickylips-site',
    repoId: 'R_kgDOWCUucQ',
    category: 'Announcements',
    categoryId: 'DIC_kwDOWCUucc4DMdaC',
  },
};
