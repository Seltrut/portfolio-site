/** @type {import('tailwindcss').Config} */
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
        '2/12': '16.6666667%',
        '1/12': '8.3333333%'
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
          '50%':{
            opacity: '0%',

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
              opacity: '0',
              left: '-100%',
              top: '-100%',
              rotate: '-90deg'
          },
          'to': { 
              opacity: '1',
              left: '5%',
              top: '70vh',
              rotate: '0deg'
          },
        },
        typewriter: {
          to: {
            left: "100%"
          }
        },
        blink: {
          '0%': {
            opacity: '0',
          },
          '0.1%': {
            opacity: '1',
          },
          '50%': {
            opacity: '1',
          },
          '50.1%': {
            opacity: '0',
          },
          '100%': {
            opacity: '0',
          },
        },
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
        'horoscope-image': 'horoscope, 1.5s ease-in-out forwards',
        'horoscope': 'horoscope 2s ease-in-out forwards'
        // 'typewriter': 'typewriter 2s steps(11) forwards',
        // 'caret': 'typewriter 2s steps(11) forwards, blink 1s steps(11) infinite 2s'
      }
    },
  },
  plugins: [],
}

