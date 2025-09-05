/** @type {import('tailwindcss').Config} */
module.exports = {
  mode: 'jit',
  purge: ['./**/templates/*.html', './**/forms.py'],
  content: ["./portfolio_site/staticfiles/*.js", "./beatthedeck/*.py"],
   safelist: [
      {
        pattern: /grid-cols-.*/,
      },
      'blur-md',
      'peer'
  ],
  theme: {
    extend: {
      screens: {
        'tallscreen': { 'raw': '(min-aspect-ratio: 13/20)'},
      },
      keyframes: {
        'open-menu': {
          '0%': { transform: 'scaleY(0)'},
          '100%': { transform: 'scaleY(1)'},
        },
        'open-menu-item': {
          '0%': { transform: 'translateX(-100vw)',},
          '100%': { transform: 'translateX(0vw)'},
        },
        'flip-deck': {
          '0%': { transform: 'rotateY(0deg)'},
          '100%': { transform: 'rotateY(180deg)'},
        }
      },
      animation: {
        'open-menu': 'open-menu 0.5s ease-in-out forwards',
        'open-menu-item-1': 'open-menu-item 0.5s ease-in forwards',
        'open-menu-item-2': 'open-menu-item 0.6s ease-in forwards',
        'open-menu-item-3': 'open-menu-item 0.7s ease-in forwards',
        'open-menu-item-4': 'open-menu-item 8s ease-in forwards',
        'open-menu-item-5': 'open-menu-item 120s ease-in 30s forwards', /** Easter egg */
        'flip-deck': 'flip-deck 0.5s ease-in-out-forwards',
      }
    },
  },
  plugins: [],
}

