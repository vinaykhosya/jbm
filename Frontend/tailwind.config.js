/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors:{
            gray:"#595A5B1A",
            primary:"#221bf0",
            lightPrimary:"#dfdefd",
            lightborder:"#f4f4fe",
            secondary:"#9747ff",
            lightSecondary:"#E9E8FD",
            lightRed:"#FFE7EE",
            lightGreen:"#F3FBF7",
            lightGray:"#EEEFEF",
            darkRed:"#ff0e56",
            darkGreen:"#16b961",
            darkGray:"#595a5b",
            background:"#e9e8fd"
            
      }
    },
  },
  plugins: [require("tailwindcss-animate")],
};
