"""Concept modules (ART-PROJECT 4.2): one file per idea of a day video, so
alternative day videos can be built side by side without editing the same
files. A day script names its module with `concept = "NAME"` (this folder's
NAME.py); render.py then calls whatever of these the module defines (all
optional), with `ctx` (render.Ctx: day, variant, sc, j, work, out, num, bpm,
beat, segs, starts, sub, sfx, emoji, duck, audio, chapters, ch_shots, …):

    def setup(ctx): ...
        Before anything is rendered: change ctx.sc (e.g. build chapters
        from the day's data), read extra files.

    SHOTS = {"quiz_card": fn}      # fn(ctx, shot, seconds, out, at)
        Shot kinds of its own: a shot with `kind = "quiz_card"` is rendered
        by fn into `out` (an H.264 file of `seconds` at 1920x1080, FPS; use
        render.ENC); `at` is where the shot starts in the finished video
        (for beat-synced cuts and for text in ctx.sub at absolute times).

    def overlay(ctx): ...
        After the standard text (title, time-lapse, chapters, end card) is
        laid out and ctx.starts is known: add text (ctx.sub), emoji
        (ctx.emoji: emoji.Overlay at absolute times), sound effects
        (ctx.sfx: (time, "note" | another job of ocwart.sfx | samples[, gain])),
        ducking, sounds.

    def music(ctx, total, sections) -> list[float] | None: ...
        The soundtrack (mono floats at core.RATE, `total` s long) instead of
        the day's band; sections = [(start, "intro" | "drive" | "groove" |
        "outro" | a chapter's `section`)]. None: the band plays.

    def render(ctx) -> Path: ...
        Makes the whole video itself: fill ctx.segs with (file, seconds,
        section), call total = ctx.timeline(), lay out text / emoji / sfx,
        then return render.assemble(ctx, total). The standard parts are
        there to reuse: render.standard_segments(ctx), standard_text(ctx),
        end_card_text(ctx, start, seconds), kenburns, clip, split, flicker,
        card, mosaic, timelapse, emoji.apply.

A concept writes only into ctx.work (build-history/.work/DAY/render-VARIANT/)
and ctx.out; shared caches (norm stills, emoji PNGs) are written atomically.
Media only from the day's real material; text goes through mask.mask.
"""
