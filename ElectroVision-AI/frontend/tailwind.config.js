/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        brand: {
          DEFAULT: "#2E75B6",
          dark: "#1F4E79",
        },
      },
    },
  },
  plugins: [],
};
