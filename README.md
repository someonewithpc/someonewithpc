<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
  <img alt="Hugo Sales, full stack and native developer in Porto. hsal.es, hugo@hsal.es" src="banner-light.svg">
</picture>

I'm a full stack and native developer in Porto, Portugal. From 2022 to 2026 I worked remotely for Visrez, building tools hotels and resorts use to plan events and show off their venues. That meant an interactive resort map in React and Mapbox, a 3D event space app in Vue and Three.js, and the Ruby on Rails backend behind both. I proposed the map product and built most of it, and it grew to dozens of clients paying around $20k a year each

You can try demos of that work at **[hsal.es](https://hsal.es)**. The site's source is in [cv](https://github.com/someonewithpc/cv)

This year a lot of my time has gone into Linux. I've sent more than 45 [kernel patches](https://lore.kernel.org/all/?q=f:hugo@hsal.es), across the AMD display driver, the DRM core and ACPI power management, and maintainers at AMD and SUSE have reviewed them. They fix display modes lost across suspend and hotplug, backlight steps that were too coarse and CPU frequency caps that ignored boost

I'm looking for my next role, in full stack or systems work. Write to [hugo@hsal.es](mailto:hugo@hsal.es)

### Upstream

When a tool I use has a bug, I'd rather fix it than work around it. Some of what got merged:

- Linux: the [eDP native-mode fix](https://lore.kernel.org/all/20261024163347.2413649-1-hugo@hsal.es/) and its KUnit tests, which AMD merged into amd-staging-drm-next
- GCC: a [fix for a GCC 16 miscompile](https://inbox.sourceware.org/gcc-patches/20261016105048.1126852-1-hugo@hsal.es/T/) that crashed FreeCAD's geometry kernel, on master and backported to GCC 16
- power-profiles-daemon: [saving the user's action and battery-aware choices correctly](https://gitlab.freedesktop.org/upower/power-profiles-daemon/-/merge_requests/240)
- Astro's Rust compiler: fixes for [combinators inside `:global()`](https://github.com/withastro/compiler-rs/pull/61) and [JSX in object literals](https://github.com/withastro/compiler-rs/pull/58)
- React: [`transitionrun`, `transitionstart` and `transitioncancel` events](https://github.com/react/react/pull/27345)
- Symfony: [ICU formatted messages in `trans`](https://github.com/symfony/symfony/pull/37371)
- {fmt}: [the `n` specifier for tuples and pairs](https://github.com/fmtlib/fmt/pull/4107)
- Leaflet's type definitions: updates for [1.8](https://github.com/DefinitelyTyped/DefinitelyTyped/pull/61339) and [1.9](https://github.com/DefinitelyTyped/DefinitelyTyped/pull/62487), then [`strictNullChecks`](https://github.com/DefinitelyTyped/DefinitelyTyped/pull/69238)

### Smaller things

- [paper](https://github.com/someonewithpc/paper): pages you turn by folding the corner, as custom elements with components for React, Vue, Svelte, Solid and Astro
- Claude Code mods: [keep-going](https://github.com/someonewithpc/claude-mod-keep-going) gets unattended sessions through usage limits, API errors and full contexts, and [compact-agents](https://github.com/someonewithpc/claude-mod-compact-agents) hands a running subagent's task to a fresh one
- [libfprint-elanpress](https://github.com/someonewithpc/libfprint-elanpress): libfprint with the elanpress driver for ELAN press fingerprint sensors and fixes not merged upstream yet, as a Nix flake

### Before that

- **GNU social, 2021 to 2022.** I was a core maintainer and led the v3 rewrite, about 1,200 commits funded by an NLnet NGI0 grant. It moved the eldest federated social network to Symfony 5 with a modular, event-driven design
- **ProtoSyn, 2021.** My startup's graphical node-based Vue app generated Julia code for protein simulations. It was a finalist at the European Innovation Academy
- **Blender, 2019.** In Google Summer of Code I made OBJ and STL import and export about three times faster

### Off the screen

I design parts in FreeCAD for my own projects and for products, and I like making physical things. For my 10 inch rack I made the mounts that hold a Banana Pi R4 router and an ONTi switch. I've also made Gridfinity bins and holders for my tools, like calipers, scissors, soldering tips and a rotary grinder
