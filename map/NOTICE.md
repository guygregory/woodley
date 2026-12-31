# Credits and licences

This static teaching site includes separately licensed data, pictures, software and type. The [source register](../research/sources.md) identifies the authors and holding institutions for the local history. Links to archives, newspapers, drawings and catalogues do not grant reproduction rights.

## History and geography

- Ordnance Survey. Reproduced with the permission of the [National Library of Scotland](https://maps.nls.uk/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [map register](../research/data/maps.json) records each scan, crop, reduction and source.

  The browser scales and aligns all 98 extracts to the model, 71 by printed grid and 27 by matching landmarks. See the [calibration and original sheets](surveys/README.md).
- Photographs retain the licences chosen by their creators. The current edition includes 55 under [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/), three under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), eight under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) and two under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [photograph register](../research/data/photos.json) preserves the original image links, credits and changes. The included frames retain their licences. Cards may show a cropped preview. Look closer displays the full local file.
- Short extracts are labelled as extracts. Retellings and original teaching prompts are identified separately. See [evidence and permissions](../research/media.md).
- © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), via Geofabrik. The [derived geographic database and method](data/README.md) are provided under the [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
- © Environment Agency copyright and/or database right 2025. All rights reserved. LIDAR Composite products under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The [data notes](data/README.md) link the three products and describe the changes.

The extra [Find a clue details](surveys/clues.json) are closer crops of the same historic Ordnance Survey sheets. Reproduced with the permission of the [National Library of Scotland](https://maps.nls.uk/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The circles, questions, dates of comparison and model alignment were added for this project. The stored regions and hashes identify the images used.

The cinema, restaurant and order lanes are original Blender geometry with simple type, based on measurements, documentary observations and estimates. [Cinema and car park sources](../research/valley.md#a-cinema-beside-the-circle) include the council files, Cinema Treasures and Reading Chronicle photographs. Those documents and photographs remain with their publishers. The classroom files include short attributed extracts and distinct labelled reconstructions. No external news photograph, advert or council drawing is bundled as a texture or slide.

## Software and fonts

- [Three.js](https://threejs.org/) r180, including GLTFLoader, [MIT licence](THREE-LICENSE.txt).
- meshoptimizer 0.22 decoder bundled with Three.js, [MIT licence](MESHOPT-LICENSE.txt).
- fflate 0.8.2 bundled with Three.js, [MIT licence](FFLATE-LICENSE.txt).
- Fraunces by Undercase Type, [SIL Open Font Licence](fonts/fraunces-LICENSE.txt).
- DM Sans by its credited designers, [SIL Open Font Licence](fonts/dm-sans-LICENSE.txt). Both Latin variable font files are served locally via their Fontsource packages.
- The [assembled landscapes](../models/README.md) include the geography credited above and carry a copy of the credits inside each scene. Native models are authored in [Blender](https://www.blender.org/). The build tools include gltfpack and esbuild. These tools are used during authoring and are unnecessary on a visitor’s device.

The site loads its script, renderer, model data, fonts, teaching images and offline materials from its own host. Opening an original record follows a link to the relevant provider. Named views are stored only in local browser storage. The site has no accounts, embedded trackers or third-party analytics. GitHub Pages provides the hosting and may log requests as described in [GitHub’s privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
