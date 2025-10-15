/** @type {import('tailwindcss').Config} */
const plugin = require('tailwindcss/plugin')
module.exports = {
  mode: 'jit',
  purge: ['./**/templates/*.html', './**/forms.py'],
  content: ["./portfolio_site/staticfiles/*.js", "./beatthedeck/*.py", "./members/forms.py"],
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
      spacing: {
        '1/12': '8.3333333%',
        '2/12': '16.6666667%',
        '5/12': '41.6666667%',
        '7/12': '58.3333333%',
        '10/12': '83.333333%',
        '11/12': '91.666667%',
        '4/11': '36.3636364%',
        '5/11': '45.4545455%'

      },
      colors: {
        'seltrut': {
          // 100: '#0E1B24',
          // 200: '#2E4143',
          // 300: '#2F8282',
          // 400: '#97C683',
          // 500: '#E7E7B0'
          // lightshade: '#F5F8F7',
          // lightaccent: '#73BDE9',
          // brand: '#F48D5C',
          // darkaccent: '#BD7378',
          darkshade: '#3F4D6F',
          light: '#ECF1F3',
          tan: '#D2C089',
          blue: '#1FBAC0',
          pink: '#CE3D71',
          dark: '#26222E',
          test: {
            100: '#ff8833'

          }
        }
      },
      fontFamily: {
        inter: ['Inter', 'sans-serif'],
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
        },
        'toast': {
          '0%': { opacity: '0%' },
          '10%': { opacity: '100%' },
          '90%': { opacity: '100%' },
          '100%': { opacity: '0%' },
        },
        'horoscope': {
          '0%': {
            display:'hidden',
          },
          '1%': {
            display:'block',
          },
          '50%':{
            opacity: '0%',
            visibility: 'visible'
          },
          '60%':{
              opacity: '20%'
          },
          '70%':{
              opacity: '40%'
          },
          '80%':{
              opacity: '60%'
          },
          '90%':{
              opacity: '80%'
          },
          '100%':{
              opacity: '100%'
          },
          'from': { 
              opacity: '0%',
          },
          'to': { 
              opacity: '100%',
          },
        },
        'star': {
          '0%': {
            transform: 'translate(100vw, 100vh) scale(1000)',
            opacity: 0
            
          },
          '99%': {
            opacity: 0.1
          },
          '100%': {
            transform: 'translate(0vw, 0vh) scale(1)',
            opacity: 1
          }
        }
      },
      animation: {
        'open-menu': 'open-menu 0.5s ease-in-out forwards',
        'open-menu-item-1': 'open-menu-item 0.5s ease-in forwards',
        'open-menu-item-2': 'open-menu-item 0.6s ease-in forwards',
        'open-menu-item-3': 'open-menu-item 0.7s ease-in forwards',
        'open-menu-item-4': 'open-menu-item 8s ease-in forwards',
        'open-menu-item-5': 'open-menu-item 120s ease-in 30s forwards', /** Easter egg */
        'flip-deck': 'flip-deck 0.5s ease-in-out forwards',
        'toast': 'toast 5s ease-in-out forwards',
        'horoscope': 'horoscope 2s ease-in-out forwards',
        'horoscope-vibe': 'horoscope 2s ease-in-out forwards',
        'star-1': 'star 1s ease-in-out forwards',
        'star-2': 'star 1.2s ease-in-out forwards',
        'star-3': 'star 1.4s ease-in-out forwards',
        'star-4': 'star 1.6s ease-in-out forwards',
        'star-5': 'star 1.8s ease-in-out forwards',
        'star-6': 'star 2s ease-in-out forwards',
        'star-7': 'star 2.2s ease-in-out forwards',
        'star-8': 'star 2.4s ease-in-out forwards',
        'star-9': 'star 2.6s ease-in-out forwards',
        'star-10': 'star 2.8s ease-in-out forwards',
      }
    },
  },
  plugins: [
    plugin(function ({ matchUtilities, theme }) {
          matchUtilities(
            {
              'animate-delay': (value) => ({
                'animation-delay': value,
              }),
            },
            { values: theme('transitionDelay') }
          )
        }),
  ],
}

