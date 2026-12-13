---
id: gaia-dr4-unlisted-transients
name: The 2015 Flash with a Five-Year Afterglow
batch_count: 163
short_description: A 2015 explosion candidate with a five-year infrared glow, and 162 more transient candidates in no registry reached
subtitle: Gaia DR4 6454113708651731456 and 162 more supernova-like transient candidates of 2014–2019 from Gaia DR4's short-lived sources · no spectra possible · candidates
claim: Gaia DR4 6454113708651731456, a new point of light that appeared between 2015-10-24 and 2015-12-01, reached G 17.65 and was followed by a five-year infrared source at the same position, and 162 further short-lived Gaia DR4 sources of 2014–2019 are supernova-like transient candidates for which a position search of the Transient Name Server was reached and returned no match within 5″, and which match no named transient or variable in the other registries reached; none has a spectrum and none can be taken now, so every one is a candidate, and 'not in the lists reached' is not proof that it was never reported.
claim_type: archival candidate
status: candidate
kind: supernova-like transient candidates (archival)
moving: false
discoverer: Ashar Ahmed Fazal (@asharahmed1)
discovered_date: '2026-12-11'
viewer: data-plot
images:
  cutout: findings/assets/gaia-dr4-unlisted-transients/cutout.webp
  cutout_label: Lead object position · Legacy Surveys DR10 colour image (DECam g, r, z; exposures of 2013–2019) · N up, E left · the event itself is not in this picture at its bright stage
  fov_arcsec: 60
  scale_label: 60″ across · 240 px of 0.25″ enlarged to 512 px
  survey: auto
  blink_surveys: []
coords:
  ra_deg: 310.407861
  dec_deg: -61.313679
  epoch_mjd: 57357.3
identifiers:
- Gaia DR4 6454113708651731456
- Gaia DR4 4643300727233868160
- Gaia DR4 5465666052499436160
- Gaia DR4 5043283712885304448
- Gaia DR4 2359002407847572480
- Gaia DR4 6650416219713037952
- Gaia DR4 4933520119920294400
- Gaia DR4 5802954885137008000
- Gaia DR4 4731734928492814592
- Gaia DR4 2358965436769379456
- Gaia DR4 3531139836656088960
- Gaia DR4 4346586038330494208
- Gaia DR4 2615379829063497856
- Gaia DR4 4960169567357572608
- Gaia DR4 6342147072341970944
- Gaia DR4 6848042096086474752
- Gaia DR4 6501536847750141184
- Gaia DR4 3654920106931212032
- Gaia DR4 6348355327308971520
- Gaia DR4 4680908972707552896
summary_rows:
- label: batch
  value: 163 transient candidates · tier A 19, tier B 144 (lead included)
  dim: counted only if the Transient Name Server was reached and had no match within 5″, and the candidate has a second telescope (A) or a host galaxy or counterpart (B)
- label: not counted
  value: 631 more candidates are in the catalogue with their registry status
  dim: 608 for which the Transient Name Server was not reached in the first run (132 of them tier C), 15 tier C with nothing at the position, and 8 dropped as doubtful
- label: shown
  value: Gaia DR4 6454113708651731456 · G 18.72 → 17.65 in 12 days · seen 161 days
  dim: not detected 38 days before and from day 282 · BP−RP 0.42 → 0.31 → 0.83 → 1.20 · 9.5″ from the centre of a spiral galaxy
- label: infrared afterglow
  value: W2 15.55 ± 0.10 (2017.7) and 15.13 ± 0.07 (2020.7); absent in 2015.8
  dim: deblended unWISE time-domain catalogue · single exposures detect it from late 2016 to 2022, centred 0.6″ from the transient and 9.8″ from the galaxy
- label: what it probably is
  value: an interacting type II supernova at z ≈ 0.037 (about 85%, judgment)
  dim: superluminous (M ≈ −22) only if the galaxy's single 1998 spectroscopic redshift of 0.172 is right, about 15% (judgment) · one spectrum of the galaxy would decide
- label: by-product
  value: Gaia alerts cover about 2 in 3 such transients at G < 19, about 1 in 25 before 2016
  dim: 'share of real short-lived transients in the clean list with a published Gaia alert: 63–66% per magnitude bin at G < 19, 23% at G 19–19.5; 4% in 2014–2015, 43% in 2016, 60% in 2017–2019'
- label: re-check 2026-12-11
  value: 'TNS asked again for the lead and all 19 tier-A members: 21 of 21 queries answered, 0 matches'
  dim: SIMBAD, ZTF/ALeRCE, VSX and NED asked for all 163; see known check · one of 7 TNS test queries for a known object came back empty
- label: reported
  value: 11 members now carry IAU names at the Transient Name Server (2026-12-12)
  dim: 'AT 2015gb (lead), AT 2014ic, AT 2016jls, AT 2015gc, AT 2015gd, AT 2015ge, AT 2017kiz, AT 2016jlt, AT 2014id, AT 2019abaz, AT 2015gf · TNS AstroNote 2026-374 · discoverer of record: Ashar Ahmed Fazal'
- label: data
  value: Gaia DR4 · WISE/NEOWISE · SkyMapper DR4 · Legacy Surveys DR10
  dim: 26,864 deg² at |b| ≥ 20° · light curves rebuilt transit by transit for 1,978 sources · public archives
viewer_data:
  export_pill: 163 unlisted transient candidates · Gaia DR4 short-lived sources
  plot:
    mode: timeseries
    x_label: Year
    y_label: 'Magnitude (Vega): Gaia G and WISE W2'
    invert_y: true
    legend_pos: bottom-right
    series:
    - label: Gaia G, 8 transits on 5 dates (epoch photometry ± 1σ)
      color: '#2563eb'
      style: points
      points:
      - [2015.9173, 18.7225, 0.0092]
      - [2015.9175, 18.704, 0.0225]
      - [2015.9495, 17.6538, 0.0081]
      - [2015.9497, 17.6549, 0.0057]
      - [2016.2084, 18.2689, 0.0071]
      - [2016.2738, 18.9082, 0.019]
      - [2016.274, 18.9062, 0.0144]
      - [2016.3586, 20.0259, 0.0256]
    - label: Gaia transits with no detection, drawn at the on-board limit of about G 20.7 (limits, not measurements)
      color: '#9ca3af'
      style: points
      points:
      - [2015.4505, 20.7]
      - [2015.451, 20.7]
      - [2015.4512, 20.7]
      - [2015.4517, 20.7]
      - [2015.4519, 20.7]
      - [2015.4524, 20.7]
      - [2015.4526, 20.7]
      - [2015.4791, 20.7]
      - [2015.4793, 20.7]
      - [2015.4798, 20.7]
      - [2015.48, 20.7]
      - [2015.4805, 20.7]
      - [2015.4807, 20.7]
      - [2015.4812, 20.7]
      - [2015.4814, 20.7]
      - [2015.4819, 20.7]
      - [2015.6593, 20.7]
      - [2015.6595, 20.7]
      - [2015.7257, 20.7]
      - [2015.7259, 20.7]
      - [2015.8126, 20.7]
      - [2015.8128, 20.7]
      - [2016.3584, 20.7]
      - [2016.689, 20.7]
      - [2016.6892, 20.7]
      - [2016.7648, 20.7]
      - [2016.765, 20.7]
    - label: WISE W2 (4.6 µm), deblended unWISE time-domain catalogue ± 1σ
      color: '#d9541e'
      style: points
      points:
      - [2017.743, 15.553, 0.101]
      - [2020.732, 15.133, 0.074]
    - label: WISE W2, half-year means of single exposures (3 or more detections; biased bright near the limit)
      color: '#f59e0b'
      style: points
      points:
      - [2017.25, 14.985]
      - [2017.75, 14.852]
      - [2018.25, 14.856]
      - [2018.75, 15.034]
      - [2019.25, 14.945]
      - [2019.75, 14.84]
      - [2020.25, 14.912]
      - [2020.75, 14.901]
      - [2021.75, 14.766]
      - [2022.25, 14.906]
reproduce:
  command: python3 findings/code/gaia-dr4-unlisted-transients/recompute.py
  files:
  - path: findings/code/gaia-dr4-unlisted-transients/recompute.py
    label: Recomputes the counting rule, the miss-rate tables and the lead object's rise and decline (standard library only)
  - path: findings/code/gaia-dr4-unlisted-transients/catalog.csv
    label: 'All 794 candidates: position, dates, peak G, visits, host, tier, one column per registry, and the ''counted'' flag (163 yes)'
  - path: findings/code/gaia-dr4-unlisted-transients/known_check_log_recheck.csv
    label: 'Re-check of this session: every query with UTC time and status (reached or failed), test queries for known objects included'
  - path: findings/code/gaia-dr4-unlisted-transients/known_check_log_10as_recheck.csv
    label: Second Transient Name Server search at 10″ for 54 catalogue objects (2026-12-11), with the VSX answers
  - path: findings/code/gaia-dr4-unlisted-transients/known_check_log_recheck_first_attempt_tns.csv
    label: The discarded first attempt of the TNS re-check, kept because its test query for a known object came back empty
  - path: findings/code/gaia-dr4-unlisted-transients/known_check_log_first_run.csv
    label: Look-ups of the run that filled the registry columns (2026-12-11), for the counted members
  - path: findings/code/gaia-dr4-unlisted-transients/clean_list_compact.csv
    label: The 3,866 sources of the clean list behind the miss-rate numbers
  - path: findings/code/gaia-dr4-unlisted-transients/miss_rate_by_magnitude.csv
    label: Share of real transients with a published Gaia alert, by mean G
  - path: findings/code/gaia-dr4-unlisted-transients/miss_rate_by_era.csv
    label: The same by year of first detection
  - path: findings/code/gaia-dr4-unlisted-transients/offline_list_completeness.csv
    label: How complete the offline supernova compendium is, tested against independent lists
  - path: findings/code/gaia-dr4-unlisted-transients/lead_gaia_epoch_photometry.csv
    label: 'Lead object: Gaia G, BP, RP per transit with errors'
  - path: findings/code/gaia-dr4-unlisted-transients/lead_gaia_onboard_record.csv
    label: 'Lead object: every predicted Gaia transit, detected or not'
  - path: findings/code/gaia-dr4-unlisted-transients/lead_unwise_w2.csv
    label: 'Lead object: deblended unWISE W2 points'
  - path: findings/code/gaia-dr4-unlisted-transients/lead_infrared_half_years.csv
    label: 'Lead object: WISE single-exposure detections per half-year, with the galaxy for comparison'
  - path: findings/code/gaia-dr4-unlisted-transients/lead_measured_numbers.csv
    label: 'Lead object: every measured and derived number with its note'
  - path: findings/code/gaia-dr4-unlisted-transients/lead_comparison_table.csv
    label: Lead object against schematic literature values for transient classes
  - path: findings/code/gaia-dr4-unlisted-transients/README.md
    label: Method, column definitions, public data sources
  repo: null
  data_inputs: 'ESA Gaia archive (gea.esac.esa.int TAP), Gaia DR4: gaiadr4.all_source_astrometry (sources with 3–40 matched transits in at most two half-years, read in 584 HEALPix level-3 tiles by source_id range), gaiadr4.onboard_detection_af_xp (transit-level record), gaiadr4.science_alerts, epoch photometry for the lead object. IRSA NEOWISE single-exposure table and the unWISE time-domain catalogue for the lead. Legacy Surveys DR10 viewer cutout. Registry look-ups as listed under known_check.'
credit:
  observed_by: 'ESA Gaia (DR4; DPAC); infrared: NASA WISE/NEOWISE and the unWISE time-domain catalogue; second-telescope detections: SkyMapper Southern Survey DR4; image: DESI Legacy Imaging Surveys DR10 (DECam)'
  measured_by: Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant
  found_by: 'Ashar Ahmed Fazal (@asharahmed1; X: x.com/asharahmedpy)'
data:
  survey: Gaia DR4 (all-source astrometry, on-board detection table, science alerts, epoch photometry); WISE/NEOWISE; SkyMapper DR4; Legacy Surveys DR10
  release: Gaia DR4 as served by the ESA archive in December 2026; other public archives read on 2026-12-11
  usage_rules: Public archive data. Acknowledge ESA/Gaia/DPAC, NASA/WISE, SkyMapper and the Legacy Surveys. The cutout is a public Legacy Surveys DR10 viewer image.
known_check:
  date: '2026-12-11'
  sources:
  - 'Run of 2026-12-11 that filled the registry columns, for the 163 counted members (5″ unless stated): Transient Name Server position search REACHED for all 163 by the counting rule, no match; Open Supernova Catalog snapshot (72,145 events, frozen 2021-01-01) 163; Gaia Science Alerts table of DR4 (source_id and 5″) 163; SIMBAD (CfA mirror) 163; ASAS-SN supernova list 163; ZTF Bright Transient Survey list 163; OGLE-IV transients 2014–2016 163; CRTS-II supernova list 163: all REACHED, no match'
  - 'Same run, partly reached: NED objects named as transients REACHED for 163, NOT REACHED for 0; ZTF alerts (ALeRCE) REACHED for 163, NOT REACHED for 0; AAVSO VSX REACHED for 16, NOT REACHED for 147 (the AAVSO API began answering HTTP 405); Skydex clone of 2026-12-10 REACHED for 127, NOT REACHED for 36'
  - 'Re-check 2026-12-11 22:10–22:53 UTC, Transient Name Server (public position search, 30″, two requests a minute): lead object asked twice and all 19 tier-A members once: REACHED 21 of 21 queries, FAILED 0; matches within 5″: 0. The other 143 tier-B members were not asked again today (rate limit). Test queries for known objects: 6 of 7 returned the object; one, the very first, came back as an empty table with HTTP 200 and returned the object when repeated 100 s later'
  - 'Re-check, SIMBAD TAP (CfA mirror), 5″, all 163: REACHED 163, FAILED 0; an object within 5″ for 36: G × 34, GiG × 1, GiC × 1. All are galaxies or galaxy groups (the hosts); none is of supernova, nova, variable-star or active-nucleus type. Two members that had a Tycho star at 3.0″ and a candidate active nucleus at 5.0″ were dropped (see Left out); test query returned SN 2018kxz'
  - 'Re-check, ZTF alerts through ALeRCE, 5″, all 163: REACHED 163, FAILED 0; alert objects within 5″: 1, namely ZTF18acueguw at 0.1″ from Gaia DR4 3654920106931212032, four alerts on 2018-12-24 to 2019-01-11, inside the Gaia window: the same event seen by ZTF, unclassified and not at the Transient Name Server. Six further members had a ZTF alert object within 5″ dated outside the Gaia window (two of them persistent sources with hundreds of alerts) and were dropped; see Left out. Test query returned a known ZTF object. ZTF began in 2018 and does not see the southern sky'
  - 'Second position search of the Transient Name Server at 10″, made for a separate registry-report package on 2026-12-11 22:08–23:22 UTC (2026-12-12 local) for 54 objects, 36 of them counted here: REACHED for all 36 (two first attempts FAILED and were repeated: no connection for the lead, HTTP 429 for one other); none within 10″ for 35, the lead included; for Gaia DR4 6615657083738811008 it returned SN 2017fwa (type Ia, discovered 2017-07-27 by SkyMapper and Pan-STARRS) 9.3″ away, a later and different event in the same galaxy (see Evidence). The same package asked VSX within 5″ for the same objects: none'
  - 'Re-check, AAVSO VSX through VizieR (CfA mirror), 5″, all 163: REACHED 126, FAILED 37; matches: 0; one test position (taken from memory) returned nothing and a second, for ASASSN-V J091307.01-703148.3, returned the star'
  - 'Re-check, NED TAP, 5″, all 163: REACHED 163, FAILED 0; a NED object within 5″ for 98, of which named or typed as a transient: 0; test query returned SN 2019sjx'
  - 'Lead object, Skydex checker scripts/check_finding.py (same commit), 2026-12-11 UTC: no hard failure; SIMBAD nearest object LEDA 356296 (galaxy in cluster) at 10.2″; NED: three galaxy entries at 8.4–10.6″ (the spiral, z = 0.172); ALeRCE/ZTF, Gaia NSS and black-hole tables, NASA Exoplanet Archive and OpenAlex clear; its VSX look-up through VizieR was UNAVAILABLE (HTTP 404) on the first run and clear (0 within 20″) on the second; Gaia DR3 lists the same source_id as an ordinary source of mean G 18.67'
  - 'Lead object, 2026-12-11: nothing within 2′ in the Transient Name Server; no telegram found for the position (web search by coordinates, weak evidence); no catalogued X-ray (eROSITA DR1, Swift, XMM slew), radio (RACS-low, SUMSS, MGPS-2) or ultraviolet (GALEX) source; not in the MIRONG list of infrared outbursts (which covers only galaxies with SDSS spectra)'
  - 'NOT CHECKED: the WISE Transients Project release and the unTimely variable-source catalogue (no position query made), ASAS-SN Sky Patrol photometry, ATLAS (needs an account), the Gaia Science Alerts web list (site unreachable; the DR4 table was used instead), Strasbourg CDS services (down), Pan-STARRS transient list (HTTP 404), CRTS CSS/MLS/SSS and OGLE-IV 2017–2019 lists (HTTP 404)'
  - 'Skydex: 461 findings at repository commit f296c94 (2026-12-12T00:04:52Z): no finding with coordinates within 30″ of any counted member (402 findings carry coordinates); no file in the repository names any of the 163 Gaia source ids'
  - 'Duplicates inside the batch: every member is a distinct Gaia DR4 source; no two counted members lie within 30″ of each other'
  result: 'None of the 163 counted members has a named transient or variable within 5″ in any registry that was reached. Two things were found and are stated: one member has ZTF alerts of the same event (unclassified, not at the Transient Name Server), and one lies 9.3″ from SN 2017fwa, which exploded more than a year after Gaia last saw the candidate. Eight earlier members were dropped as doubtful. ''No match'' is weaker than it sounds, in four ways. (1) The Transient Name Server began in 2016, and 102 of the 163 date from 2014–2015, when discoveries by several surveys were not always centrally recorded; the offline compendium used for those years holds 70–99% of what each tested survey announced. (2) A single empty reply from the Transient Name Server is not fully reliable: in this session one test query for a known object came back empty and found the object when repeated; in the first run it found 24 of 25 published transients. Only the lead, the 19 tier-A members and the 36 members of the 10″ re-check (43 members in all) were asked a second time. (3) VSX was reached for 16 members in the first run and through VizieR for 126 today. (4) Lists that could not be reached are named above. A look-up that failed or was not made is recorded as such, never as a non-match.'
reported_to: 'Transient Name Server, 2026-12-12: 11 members reported by Ashar Ahmed Fazal (reporting group: none) and named AT 2015gb (the lead object), AT 2014ic, AT 2016jls, AT 2015gc, AT 2015gd, AT 2015ge, AT 2017kiz, AT 2016jlt, AT 2014id, AT 2019abaz and AT 2015gf, all as PSN (possible supernova), unclassified. TNS AstroNote 2026-374 (2026-12-12) describes the lead object and lists the other ten. The other 152 members: not reported.'
---

All 163 objects are **candidates**. Each is a source that Gaia saw on a handful of transits in one or two neighbouring half-years between 2014 and 2019 and never otherwise. None has a spectrum, and none can be taken now: the events faded years ago.

## Evidence

**The search.** Gaia DR4 is the first release that lists every source the mission built, including those seen only a few times. From `gaiadr4.all_source_astrometry`, all sources with 3–40 matched transits confined to one or two adjacent half-years were read over 26,864 deg² (|b| ≥ 20°, outside the Magellanic Clouds). Cuts: mean G < 19.5, at least 4 transits on at least two dates 4 days apart, no long-lived Gaia source within 2″, not in a swarm of sources, no G < 16 star within 5″, not a published Gaia alert. That leaves 2,266 sources. For 1,953 of them (and 25 published alerts as a control) the transit-by-transit record was rebuilt from the on-board detection table, including the transits on which nothing was detected.

**Tests every candidate passed.** At least 4 detections in at least 2 visits more than a day apart; on-board positions within 0.3″ rms and no shift between first and last visit (which excludes Solar System bodies: the same position on dates at least 4 days apart); detected on at least 60% of the valid transits between first and last; no jump above 1 mag within a visit; not on the scan-direction spike of a bright star at every detection; not inside a magnitude-dependent radius of a star brighter than G 16; no major planet within 1.5°. Of the 163 counted, 162 were seen in both of Gaia's telescopes and 131 are bracketed by valid non-detections before and after.

**Known objects, recovered without being told where they are.**
- Published Gaia alerts: of 6,235 in the search area, 4,457 are short-lived sources by this definition and 1,602 (36% of those) survive every catalogue cut; 22 of a random 25 pass the light-curve tests (failures: 2 inside a bright-star radius, 1 with fewer than 4 detections).
- ASAS-SN supernovae 2014–2020 in the area: a few-transit Gaia source lies within 3″ of 489 of 923, and 190 are in the clean list.
- Of all 1,686 sources that pass the light-curve tests, 649 turned out to be already known in some list; those are not in this batch.

**What the cuts throw away.** About two thirds of published short-lived alerts: those with fewer than 4 transits or a single date, those fainter than G 19.5, and those within 2″ of a long-lived Gaia source (a supernova close to a galaxy nucleus that Gaia detects is discarded with the close-pair artefacts). The search is therefore neither complete nor uniform.

**Purity.** In a random draw of 60 from the clean, non-alert sources, 54 are stationary multi-day sources (failures: 2 bright-star radius, 2 patchy detection, 2 too few detections). Faint persistent stars or galaxy cores that mimic a transient were 30 of 399 in the first stage (8%) and are set aside by rule (140 in all). A further 104 candidates were removed for evidence of an active nucleus or a variable star (an AGN-type object within 2″, WISE colour W1−W2 ≥ 0.8, a star-like counterpart at quiescence, ZTF detections outside the Gaia window, a VSX entry). **No false-positive rate was computed for the batch.** The known ways a member can be wrong are: already reported under a name that none of the lists reached carries; a flare of an active nucleus (the 16 members within about 1″ of a galaxy centre are the most exposed); a luminous variable star or bright knot in a nearby galaxy; and for tier B, no second telescope.

**Members to treat with extra care.** The 16 nuclear members could be flares of unrecognised active nuclei. Gaia DR4 6615657083738811008 (Gaia detections 2015-11-02 to 2016-05-10, not detected from 2016-06-15; 5.4″ from the centre of ESO 467-G042) lies 9.3″ from SN 2017fwa, a type Ia supernova discovered on 2017-07-27 in the same galaxy. The position differs by 9.3″ and the supernova appeared 14 months after Gaia's last detection, so this is a different event and the member is kept; two transients in one galaxy within two years is unusual and is a reason to look at this one again. Gaia DR4 3654920106931212032 (nuclear) has four ZTF alerts inside the Gaia window (ZTF18acueguw): an independent detection of the same event, which also means an alert stream had already flagged it, without a classification or a report.

**Dropped at the re-check (8).** The re-check of 2026-12-11 showed that the automatic rule "ZTF detections outside the Gaia window" had missed six members: two with a persistent ZTF alert source at the position (756 and 657 alerts from 2018 to 2026; they had been counted as tier A on the strength of that ZTF source) and four with a single ZTF alert within 5″ years after the Gaia window. Together with the two members that had a Tycho star and a candidate active nucleus nearby, they are out of the count; they are listed under Left out and remain in `catalog.csv` with the reason.

**Tiers.** A (19): also detected by another telescope inside the Gaia window and at no other time; for 18 this is SkyMapper and for 1 ZTF. Several rest on a single SkyMapper image. For the 13 tier-A candidates of the first stage the SkyMapper images of other nights were checked (11–40 nights each, 2014–2021): the object is in none of them. B (144): Gaia only, with a host galaxy or a counterpart at the position. Tier C (Gaia only, nothing at the position) is not counted.

**The lead object, Gaia DR4 6454113708651731456.** Eight Gaia transits on five dates, in both telescopes, on-board positions within 0.08″ rms, bracketed by 18 valid non-detections before and 3 after. It was set aside by the automatic rule "star-like counterpart at quiescence", because the Legacy Surveys DR10 catalogue has a point source of r = 22.6 at 0.02″; the deeper look shows that DES DR2 classes the object there as extended (g 21.15, r 20.76, half-light radius 1.9″), a blue clump of the galaxy's outer disc or light of the event itself in a 2013–2019 stack. The automatic rule was therefore **overridden by judgment** for this one object and it was put back by hand: what the rule took for a star at quiescence is, on the deeper catalogue, a resolved patch of the host galaxy (or the event's own light in the stack), not a star. No other object set aside by a rule was reinstated. A reader who prefers the automatic rule should discount the lead object accordingly. The infrared source: 94 single-exposure WISE detections within 3.5″, centred 0.55″ and 0.26″ from the transient (the galaxy's own detections are 9.8″ away); none of 292 exposures in 2010; counts per two years 3, 3, 30, 39, 16, 3 from 2014–15 to 2023–24, while the galaxy stays constant at W1 15.5. The deblended unWISE catalogue lists it as a separate W2 source in 2017 and 2020 and not in 2015.

## Measured

**Lead object** (RA 310.40786°, Dec −61.31368°; 20h41m37.9s, −61°18′49″).

| Date | Day | Gaia G | BP−RP | Transits |
|---|---|---|---|---|
| 2015-10-24 | −38.1 | not detected (limit about 20.7) | | 2 |
| 2015-12-01 | 0.0 | 18.720 ± 0.013 | 0.42 ± 0.05 | 2 |
| 2015-12-13 | 11.8 | 17.655 ± 0.005 | 0.31 ± 0.03 | 2 |
| 2016-03-17 | 106.5 | 18.269 ± 0.007 | 0.83 ± 0.05 | 1 |
| 2016-04-10 | 130.4 | 18.907 ± 0.011 | 1.20 ± 0.06 | 2 |
| 2016-05-11 | 161.4 | 20.026 ± 0.026 | 0.91 ± 0.12 | 1 |
| 2016-09-09 | 282 | not detected | | 2 |

- Rise 1.06 mag in 11.8 days; no Gaia visit for the next 95 days, so the true peak may be brighter and later. Fade of 0.65 mag per 100 days from day 12 to day 106, then 3.2 mag per 100 days.
- Infrared: W2 = 15.55 ± 0.10 at 2017.74 and 15.13 ± 0.07 at 2020.73 (unWISE, deblended); not detected at 2015.77 (fainter than about 15.9). Single exposures give W2 ≈ 14.9 and W1 ≈ 16.1 but are biased bright near their limit; W1 = 16.4 ± 0.3 is adopted. Absent to 2016.3, plateau 2017.0–2022, gone by 2023.
- Offset from the centre of the spiral galaxy: 9.5″ (1.3 to 1.8 half-light radii). The galaxy: r = 17.05, g−r = 0.42; spectroscopic redshift 0.17224 ± 0.00027 (ENACS, Katgert et al. 1998, emission lines only); photometric redshifts 0.037 (0.028–0.047, Legacy Surveys DR10) and 0.026 ± 0.030 (Legacy Surveys DR8).
- Gaia has a two-parameter astrometric solution only (no parallax or proper motion). Galactic latitude −36.7°. The same source_id is in Gaia DR3 as an ordinary source of mean G 18.67: catalogued, but not flagged or announced as a transient in anything that was reached.
- No catalogued X-ray or radio source: eROSITA DR1, Swift, XMM slew; RACS-low, SUMSS, MGPS-2 (typical survey limits, not measured at the position).

**The batch** (163; full table in `catalog.csv`). First detection by year: 2014: 27, 2015: 75, 2016: 33, 2017: 14, 2018: 9, 2019: 5. Brightest Gaia visit: median G 18.4 (range 16.5–19.8); on-board magnitudes are rough (0.1–0.3 mag). Context: offset from galaxy 140, nuclear 16, no counterpart 6, stellar outburst 1 (the last is the lead object's automatic class). 69 members besides the lead have a redshift for a galaxy within 30″.

Tier A members:

| Gaia DR4 source | RA, Dec (deg) | Gaia dates | Brightest G | Visits | Context | Host z | Second telescope |
|---|---|---|---|---|---|---|---|
| Gaia DR4 4643300727233868160 | 34.69871, -74.67395 | 2014-11-10 to 2015-01-31 | 17.33 | 4 | offset from galaxy |  | SkyMapper: 7 detections |
| Gaia DR4 5465666052499436160 | 151.75730, -27.65621 | 2016-01-06 to 2016-06-28 | 17.55 | 4 | offset from galaxy | 0.014 | SkyMapper: 1 detections |
| Gaia DR4 5043283712885304448 | 19.83196, -21.89928 | 2015-08-11 to 2015-11-21 | 17.61 | 4 | offset from galaxy |  | SkyMapper: 1 detections |
| Gaia DR4 2359002407847572480 | 15.74836, -16.83968 | 2015-08-11 to 2015-08-20 | 17.75 | 2 | nuclear |  | SkyMapper: 4 detections |
| Gaia DR4 6650416219713037952 | 281.66088, -54.87012 | 2017-03-24 to 2017-05-17 | 18.00 | 3 | no counterpart |  | SkyMapper: 1 detections |
| Gaia DR4 4933520119920294400 | 16.51059, -46.39597 | 2014-10-16 to 2015-01-17 | 18.12 | 4 | offset from galaxy | 0.029 | SkyMapper: 1 detections |
| Gaia DR4 5802954885137008000 | 268.33693, -74.40735 | 2015-06-20 to 2015-10-19 | 18.19 | 5 | no counterpart |  | SkyMapper: 4 detections |
| Gaia DR4 4731734928492814592 | 58.10389, -54.36798 | 2016-09-25 to 2016-12-01 | 18.28 | 3 | no counterpart |  | SkyMapper: 5 detections |
| Gaia DR4 2358965436769379456 | 16.64767, -16.81706 | 2015-08-21 to 2015-11-12 | 18.58 | 2 | offset from galaxy |  | SkyMapper: 1 detections |
| Gaia DR4 3531139836656088960 | 168.45016, -28.85609 | 2015-06-21 to 2015-08-12 | 18.61 | 3 | offset from galaxy |  | SkyMapper: 2 detections |
| Gaia DR4 4346586038330494208 | 240.95442, -10.16962 | 2015-07-12 to 2015-07-27 | 18.66 | 2 | nuclear |  | SkyMapper: 3 epochs inside the window brighter by 0.6 mag than 2 outside |
| Gaia DR4 2615379829063497856 | 336.35956, -9.04177 | 2016-06-09 to 2016-06-30 | 18.67 | 2 | nuclear |  | SkyMapper: 7 epochs inside the window brighter by 1.9 mag than 2 outside |
| Gaia DR4 4960169567357572608 | 25.47254, -41.24336 | 2014-10-17 to 2014-11-06 | 18.67 | 2 | no counterpart |  | SkyMapper: 2 detections |
| Gaia DR4 6342147072341970944 | 325.02537, -86.35308 | 2018-07-25 to 2018-08-24 | 18.70 | 2 | no counterpart |  | SkyMapper: 6 detections |
| Gaia DR4 6848042096086474752 | 306.29939, -26.18101 | 2015-09-12 to 2016-05-05 | 18.81 | 6 | nuclear |  | SkyMapper: 1 detections |
| Gaia DR4 6501536847750141184 | 352.24203, -52.32068 | 2019-04-24 to 2019-07-21 | 18.92 | 4 | offset from galaxy |  | SkyMapper: 1 detections |
| Gaia DR4 3654920106931212032 | 220.17213, +1.32977 | 2018-12-16 to 2019-02-03 | 18.94 | 3 | nuclear | 0.050 | ZTF/ALeRCE ZTF18acueguw ndet=4 MJD 58477-58495 class None |
| Gaia DR4 6348355327308971520 | 315.57177, -81.75222 | 2019-08-29 to 2019-09-22 | 19.03 | 2 | no counterpart |  | SkyMapper: 2 detections |
| Gaia DR4 4680908972707552896 | 55.95934, -59.22873 | 2018-12-29 to 2019-03-01 | 19.17 | 3 | offset from galaxy |  | SkyMapper: 2 detections |

**By-product: how many such transients had a published Gaia alert.** Among the sources of the clean list, the share of real transients that carry a published Gaia alert is A·p / (A·p + N·r), where A is the number of published alerts, p = 22/25 the share of alerts that pass the same light-curve tests, N the number of other sources and r the share of the measured ones that pass the tests and are not persistent sources or galaxy cores.

| Mean G | Published alerts (A) | Other sources (N) | Measured | Real share (r) | With a published alert | Without |
|---|---|---|---|---|---|---|
| 0-17.5 | 139 | 99 | 99 | 64% | 66% | 34% |
| 17.5-18 | 145 | 99 | 99 | 77% | 63% | 37% |
| 18-18.5 | 317 | 201 | 201 | 75% | 65% | 35% |
| 18.5-19 | 601 | 408 | 408 | 76% | 63% | 37% |
| 19-19.5 | 398 | 1459 | 1146 | 81% | 23% | 77% |
| 0-19.5 | 1600 | 2266 | 1953 | 78% | 44% | 56% |

| First detected | Published alerts | Real transients without an alert (measured) | With a published alert | Without |
|---|---|---|---|---|
| 2014-2015 | 33 | 590 | 4% | 96% |
| 2016 | 286 | 286 | 43% | 57% |
| 2017-2019 | 1267 | 647 | 60% | 40% |

Caveats, all of which matter: this is the population that survives this search's cuts (at least 4 transits on two dates, G < 19.5, not within 2″ of a long-lived source), not all transients; "real" means a stationary multi-day source that is not persistent, so it includes events known from other surveys, about 5% that were later set aside as active nuclei or variable stars, and whatever artefacts the tests let through; p rests on 25 objects; in the faintest bin only 1,146 of 1,459 were measured; the era table assigns alerts by the year in their name and scales the unmeasured sources by one overall factor (1.16); and Gaia's alert stream was only starting up in 2014–2015, so the low early share describes its coverage then, not a fault. The by-era table was computed for this entry from the stored tables; the by-magnitude table reproduces the stored one.

## Inferred

- **That the members are supernovae** is inferred from weeks-long light curves, host galaxies and, where a redshift exists, absolute magnitudes: for the 69 members with a host redshift the brightest Gaia visit corresponds to a median M_G of -18.2 (range -20.3 to -16.2), the range of ordinary supernovae. Hosts are the nearest catalogued galaxy within 30″ (or a galaxy seen in the cutout); no chance-alignment test was made for the batch. Peak magnitudes are the brightest Gaia visit, not the true peak.
- **Lead object, the two readings.** At z = 0.037 (photometric): M_G = −18.4 on day 12, a slowly fading phase of about 90 rest-frame days and then a drop, the behaviour of a type II supernova with a plateau; infrared luminosity about 4 × 10⁴¹ erg/s for five years (about 6 × 10⁴⁹ erg), dust near 920 K: a luminous type II supernova interacting with gas shed earlier by the star. At z = 0.172 (the 1998 spectrum): M_G = −21.8 and about 10⁴³ erg/s in the infrared (about 1.3 × 10⁵¹ erg): a superluminous interacting supernova. Blackbody values come from two bands and are uncertain by a factor of about 3. Standard cosmology; no extinction correction.
- **Why the nearer distance is preferred:** two independent photometric redshifts, the galaxy's blue colours, its faintness in the infrared and its size (at 0.172 it would have a half-light radius of 21 kpc). The 1998 measurement used emission lines only, and its catalogue magnitude for the galaxy is about 1 mag brighter than modern photometry, so the fibre may have included the star 7″ away.
- **What it is not:** a type Ia supernova (excluded by the 0.6 mag fade over 94 days); a tidal disruption (9.5″ from the galaxy centre, reddening, fast final drop); a Galactic nova or dwarf nova (a five-year infrared source and a 95-day stay within 0.6 mag of maximum).
- **Association with the spiral:** chance of a random point within 9.5″ of an r < 17.3 galaxy about 3 × 10⁻⁴ (from published counts).

## Confidence

All of these are **judgment**, not computed probabilities, except where a count is given.
- That each member was a real, stationary, weeks-long event on the sky: high for tier A (a second telescope), fairly high for tier B. Basis: the light-curve tests, 22 of 25 published alerts passing them, and 54 of 60 random sources being stationary multi-day sources (counts).
- That a given member is a supernova and not an AGN flare or a stellar outburst: moderate; lower for the nuclear ones.
- That a given member was never reported anywhere: moderate at best for 2014–2015 events, better from 2016. Some of these are surely known under survey names that none of the lists reached carries.
- Lead object: real, about certain. Interacting type II supernova at z ≈ 0.037: about 85%. Superluminous at z = 0.172: about 15%. Associated with the spiral: about 95%. These three figures are judgment.

## Left out

- **631 further candidates of the final list are not counted** and are in `catalog.csv` with `counted = no`: 608 for which the Transient Name Server was not reached in the first run (rate limit of two anonymous searches a minute), 15 of tier C for which it was, and 8 dropped as doubtful. They are not claimed here.
- **Dropped as doubtful (8):** Gaia DR4 4921721982196880128 (SIMBAD lists a Tycho star, TYC 8465-789-1, 3.0″ away; not resolved); Gaia DR4 1065406911684144000 (5.0″ from a galaxy that SIMBAD classes as a candidate active nucleus); Gaia DR4 1653061070314834176 and Gaia DR4 1624366359449951360 (ZTF alert sources ZTF18aakvzzq and ZTF18aasbjbq at the position with 756 and 657 alerts from 2018 to 2026: persistent, not transients); Gaia DR4 2975982500100480512 (ZTF22ablapol, one alert at 0.08″ in October 2022, four years after the Gaia window: the position was active again); Gaia DR4 2663267168225134464, Gaia DR4 1447357455668594176 and Gaia DR4 2480148969819203200 (single ZTF alerts at 1.7″, 4.5″ and 4.9″ in 2024, 2021 and 2022).
- **17 candidates for which the Transient Name Server was reached only in the later 10″ re-check** are not added to the count (their other registry columns were not re-examined); they are marked in `catalog.csv`. One of them, Gaia DR4 1365352103191784960 (Gaia detections 2015-03-13 to 2015-07-16), lies 6.2″ from AT 2022cwg, a ZTF transient discovered on 2022-02-13: a different date by seven years, but it was never counted here.
- 104 candidates removed for AGN or variable-star evidence (the lead object was one of them and is the only one put back); 140 persistent sources or galaxy cores; 649 already known.
- 313 clean sources whose light curves were not rebuilt, and everything fainter than mean G 19.5.
- Not obtained: Legacy Surveys DR10 catalogue and NOIRLab single-epoch measurements for most members (database errors), ATLAS forced photometry (needs an account), Pan-STARRS single detections. South of Dec −30° the only deep catalogue reached for most members is SkyMapper (r about 21), so "no counterpart" is weaker there.
- For the lead: DECam single-epoch images (archive search failed), ASAS-SN Sky Patrol, and position queries of the two newer infrared transient catalogues, so the infrared flare may already sit unremarked in one of them.

## Open questions

- **One spectrum of the spiral galaxy** (r = 17, emission lines) gives its redshift and decides between the two readings of the lead object.
- The Transient Name Server should be asked for the 591 candidates it has not answered for, and asked twice for every member; a match removes that object from the list.
- Were any of the 2014–2015 events announced by CRTS, MASTER, OGLE, LSQ, Pan-STARRS or others under names that the compendium missed?
- Archival images from surveys that covered these dates (DECam, ATLAS, ASAS-SN, Pan-STARRS) would give tier B a second telescope.
- Reporting to the Transient Name Server has not been done. Its guidance (read 2026-12-11) says nothing about pre-2016 events, batches from a new user or AI-assisted reports; those would have to be asked first.

## Reproduce

`python3 findings/code/gaia-dr4-unlisted-transients/recompute.py` (Python 3, standard library) reads `catalog.csv`, `clean_list_compact.csv` and `lead_gaia_epoch_photometry.csv` and prints the counting rule and its result, the registry status of the counted members, both miss-rate tables and the lead object's rise and decline. The light curves themselves were rebuilt from the Gaia archive with scripts that are not in this repository; `README.md` describes each step, the archive tables and the columns. `known_check_log_recheck.csv` holds every query of the re-check with its UTC time and status.

## Corrections

**2026-12-13: reported to the Transient Name Server.** On 2026-12-12 eleven members were reported to the Transient Name Server as possible supernovae (PSN) and received IAU designations. The ten besides the lead object are tier-A members that sit next to a galaxy; five of them were cleared first by a deep-image check for a faint star at the position. Three further tier-A members were held back: two have a faint point source at the position and one lies 0.86″ from a galaxy nucleus. The lead object is described in TNS AstroNote 2026-374 ([wis-tns.org/astronotes/astronote/2026-374](https://www.wis-tns.org/astronotes/astronote/2026-374)), which asks for a spectrum of its host galaxy. The bullet under Open questions that says reporting has not been done is out of date for these eleven.

| TNS name | Gaia DR4 source |  |
|---|---|---|
| [AT 2015gb](https://www.wis-tns.org/object/2015gb) | Gaia DR4 6454113708651731456 | lead object |
| [AT 2014ic](https://www.wis-tns.org/object/2014ic) | Gaia DR4 4933520119920294400 | |
| [AT 2016jls](https://www.wis-tns.org/object/2016jls) | Gaia DR4 5465666052499436160 | |
| [AT 2015gc](https://www.wis-tns.org/object/2015gc) | Gaia DR4 5043283712885304448 | |
| [AT 2015gd](https://www.wis-tns.org/object/2015gd) | Gaia DR4 2358965436769379456 | |
| [AT 2015ge](https://www.wis-tns.org/object/2015ge) | Gaia DR4 3531139836656088960 | |
| [AT 2017kiz](https://www.wis-tns.org/object/2017kiz) | Gaia DR4 6650416219713037952 | |
| [AT 2016jlt](https://www.wis-tns.org/object/2016jlt) | Gaia DR4 4731734928492814592 | |
| [AT 2014id](https://www.wis-tns.org/object/2014id) | Gaia DR4 4960169567357572608 | |
| [AT 2019abaz](https://www.wis-tns.org/object/2019abaz) | Gaia DR4 6501536847750141184 | |
| [AT 2015gf](https://www.wis-tns.org/object/2015gf) | Gaia DR4 3651061164714562304 | |

All eleven remain unclassified: there is no spectrum, and none can be taken of the events themselves.
