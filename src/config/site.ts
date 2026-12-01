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
    shortLabel: 'HOMELAB',
    color: '#14B8A6',
    description: 'Proxmox, TrueNAS, Home Assistant, Obsidian & scripts',
  },
  retro: {
    label: 'Retro & Builds',
    shortLabel: 'RETRO & BUILDS',
    color: '#F59E0B',
    description: 'RomM, handhelds, arcade cabinet, woodworking & crafts',
  },
  flight: {
    label: 'RC Flight',
    shortLabel: 'RC FLIGHT',
    color: '#38BDF8',
    description: 'Fingal MFC, maiden flights, model aircraft & outdoors',
  },
  community: {
    label: 'Community',
    shortLabel: 'COMMUNITY',
    color: '#F43F5E',
    description: 'Navan Dragons softball, dodgeball & Music Bingo',
  },
};

export const SITE = {
  name: 'lickylips',
  title: 'lickylips — The Lab Mindset, Built & Shared in Public',
  description:
    'A hands-on personal workshop where Seán builds homelab systems, revives retro hardware, flies RC planes, and learns in public.',
  author: "Seán O'Brien",
  url: 'https://lickylips.me',
  youtube: 'https://www.youtube.com/@lickylips',
  github: 'https://github.com/lickylips',
  giscus: {
    repo: 'lickylips/lickylips-site',
    // Populate these two IDs from https://giscus.app/ after enabling GitHub Discussions
    repoId: '',
    category: 'Blog Comments',
    categoryId: '',
  },
};
