---
description: A one-sentence summary of what this protocol does. This becomes the page's search-engine description, so write it for someone who has not opened the page yet.
---

% ---------------------------------------------------------------------------
% PROTOCOL TEMPLATE
%
% Copy this file to protocols/<your-protocol-name>.md and fill it in. It is
% excluded from the site in myst.yml, so this file itself is never published;
% your copy is, once you add it to toc: in myst.yml.
%
% Lines beginning with "%" are MyST comments. They stay in the file and never
% reach the reader, so the guidance below can be left in place while you
% draft and deleted when you are done.
%
% Five sections, in this order: Materials, Time, Safety, Protocol, Expected
% result. Keep the order even if a section is short. A reader who has used
% one protocol should be able to find their way around the next one without
% looking.
%
% Before opening a pull request:
%   - add `- file: protocols/<your-file>.md` under toc: in myst.yml
%   - run `python3 tools/site/build.py` and fix anything it reports
%   - see CONTRIBUTING.md for the rest of the workflow
% ---------------------------------------------------------------------------

# Title of the protocol

% Say where it came from. Most protocols here are adapted from a supplier's
% published method, and naming it tells the reader where to go for the
% primary source and the fine print. If it is your own, say that instead.

Adapted from "<name of the source protocol>" from <supplier or author>.

## Materials

% Everything needed to run the protocol, as a plain list. Reagents, enzymes,
% buffers, consumables, and equipment all go here together. Name the kit or
% enzyme you actually used, because concentrations and buffers differ between
% suppliers.
%
% Protocols stay generic: no lab-specific detail such as which freezer a
% reagent lives in or what a tube is labelled. Notes on the knobs another lab
% can turn are welcome.

- Reagent or enzyme, with its concentration if that matters
- Buffer, naming the one the supplier specifies
- Consumables (tubes, plates, tips)
- Equipment (thermocycler, heat block, ice bucket)

## Time

% Two numbers, so a reader can tell whether this fits in the afternoon they
% have left. Hands-on time is the time you are actually at the bench; total
% time includes incubations, cycling, and overnight steps.
%
% If the protocol has a natural stopping point, say where it is. "Can be left
% at -20 C overnight after step 6" is one of the most useful lines you can
% write for someone new.

- **Hands-on:** <e.g. 15 minutes>
- **Total:** <e.g. 2 hours, or overnight>
- **Stopping point:** <where the protocol can be paused, or "none">

## Safety

% What could hurt someone, and what to do about it. Be specific and brief:
% name the hazard, then the handling, then the waste.
%
% Things worth checking for in your own protocol:
%   - stains and dyes that bind DNA, and the transilluminator used to see them
%   - UV light, and whether a blue-light box is an option instead
%   - open flames and anything flammable near them
%   - cryogens: liquid nitrogen, dry ice, and the burns and asphyxiation risk
%   - solvents and cryoprotectants that carry things through skin
%   - anything that goes in a separate waste stream rather than down the sink
%   - biological material, and what containment level it needs
%
% "None beyond standard lab PPE" is a legitimate answer for a protocol that
% is genuinely just pipetting buffers, and is better than padding. Write it
% plainly if that is the case.
%
% A pull request that changes this section is flagged for extra review
% regardless of size. See the PR template.

<Hazard>: <how to handle it>. <How to dispose of it.>

## Protocol

% Numbered steps, one action each, in the order they happen. Give every
% number a unit: volume, concentration, temperature, and duration. A step
% with a temperature but no duration is the single most common gap in a
% protocol, so check for it before you open the pull request.
%
% Reaction set-ups go in a table, with a Total row. Put the table inside the
% step that uses it, indented by four spaces so it stays part of that step.
%
% Mark a step "***Optional***" if it can be skipped, and say what skipping it
% costs. Say which steps are controls and what each one tells you, since a
% reader new to the bench will not know a vector-only control from a
% no-template control.
%
% Write the numbers as 1, 2, 3. Do not rely on Markdown renumbering them.

1. First step. Name the reagent and the amount.
2. Second step.

    | Component | Volume (µL) | Final concentration |
    |---|---|---|
    | Buffer (10X) | 2 | 1X |
    | Nuclease-free water | to 20 | — |
    | **Total volume** | **20** | |

3. Third step. Give the temperature *and* the duration.
4. ***Optional***: a step that can be skipped, and what you lose by skipping it.
5. Where the product is stored, and at what temperature.

## Expected result

% What the reader should see if it worked, and the most common ways it does
% not. This is the section that turns a recipe into something a beginner can
% learn from, and it is the one most often left out.
%
% Say what success looks like concretely: a band at a size, a yield in a
% range, a number of colonies, a colour. Then say what the usual failure
% looks like and what it points at. If a control appears in the Protocol
% above, this is where it pays off, so say what each control should show.
%
% Resist the urge to write a full troubleshooting table. Two or three common
% outcomes are more use than twenty.

<What success looks like, concretely.>

<The usual failure mode, and what it suggests.>

% If a control is run in the Protocol section, say what it should show.
