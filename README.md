# Koustav Pattanayak — Portfolio

A responsive portfolio built with React and Vite.

## Run locally

1. Install Node.js if needed.
2. Open a terminal in this folder.
3. Run `npm install`.
4. Run `npm run dev` and open the local URL shown in the terminal.

## Add certificate links

Open `src/certifications.js` and put each certificate's URL between the quotes next to `url`. For example:

```js
url: 'https://www.coursera.org/account/accomplishments/...',
```

Save the file. A certificate becomes clickable once its URL is set. Empty URLs display a normal non-clickable certificate. Update titles and issuing organizations if needed.

## Edit projects and contact details

Project descriptions and links are in `src/main.jsx`. Styling is in `src/style.css`. The LinkedIn, GitHub and email links appear near the bottom of `src/main.jsx`.

## Production build

Run `npm run build`. The `dist` folder contains the compiled website and can be deployed to a static hosting provider.

This ZIP contains a copy of the source only; changing it does not update an existing hosted preview automatically.
