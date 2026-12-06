export const NAV = [
  { href: '/', label: 'Home', icon: 'home' },
  { href: '/games/', label: 'Games', icon: 'games' },
  { href: '/about/', label: 'About', icon: 'about' },
  { href: '/contact/', label: 'Contact', icon: 'contact' },
];

export const isActive = (href, pathname) => (href === '/' ? pathname === '/' : pathname.startsWith(href));
