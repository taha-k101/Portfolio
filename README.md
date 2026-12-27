# Taha Kapadia · Software Engineer

[Résumé](public/Taha-Kapadia.pdf) · [LinkedIn](https://www.linkedin.com/in/taha-kapadia-76592923b) · [Email](mailto:tahakap53@gmail.com) · [ThermalODE demo](https://thermal-ode.vercel.app/)
<!-- Add the production portfolio link here after deployment. -->

![Portfolio showing the interactive pixel village](preview.png)

I built this static Astro site around a question I want visitors to answer quickly. What have I built, and how did it work?

The project cards start with the problem and open into implementation details. Click a house or move with WASD or the arrow keys and press Enter near a door. The cinema lists the four featured projects and the wider project archive. Quick view skips the map. The ThermalODE cover is a generated illustration, not measured telemetry.

Switch to [night mode](docs/night.png) for stars and fireflies, or browse the [cinema posters](docs/cinema.png). The pause control freezes the scenery. Reduced motion preferences are respected automatically.

## Local development

Use Node.js 24 and npm.

```sh
npm ci
npm run dev
```

Run `npm run build` to generate `dist/` and `npm run preview` to check the production output. No API keys are needed.

## Editing and deployment

- Edit the ordered cards in [projects.ts](src/projects.ts) and the timeline in [index.astro](src/pages/index.astro).
- Keep the downloadable PDF in public/ free of private contact details.
- Import this repository into Vercel using the Astro preset and Node 24. Use the repository root, build with `npm run build` and serve `dist/`.
- After deployment, add the production URL to both READMEs and the repository's About field. [PROFILE.md](PROFILE.md) is the draft for the separate GitHub profile README.
