---
theme: ./theme
title: Rosenxt Presentation
transition: slide-left
mdc: true
themeConfig:
  footer: Title of presentation, Presenter
  # date: 11/30/2026        # defaults to today
  # company: Rosenxt Linegy # used in the disclaimer
  # disclaimer: false       # or a custom text
---

# Headline with two lines

## Subtitle placed here

Speaker | Location | Date

---
layout: agenda
---

# Agenda

1. Introduction
2. Market overview
3. Our solution
4. Next steps

---
layout: section
number: 1
---

# This is a chapter headline

---

# Text slide

Body text uses Arial 18 pt, headlines Arial Black.

- First level bullet
  - Second level bullet
  - Another second level bullet
- Back to the first level

---
layout: two-cols
---

# Two columns

::left::

### Left column

- Point one
- Point two

::right::

### Right column

- Point three
- Point four

---
layout: image-right
variant: purple
split: 1/3
---

# Text box with image

Use `image:` to set your own picture, `variant:` for the box colour and
`split:` for its width.

---
layout: quote
variant: purple
---

# "A quote that inspires the audience."

Author, Position

---
layout: contact
name: Jane Doe
position: Position
phone: +49 000 000000
email: jane.doe@rosenxt.com
website: www.rosenxt.com
---

# Get in touch

---
layout: end
---
