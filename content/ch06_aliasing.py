import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Chapter 6: Sampling, Aliasing, and Reconstruction

    Every digital signal began life as a continuous one. An EEG amplifier, a
    microphone, an accelerometer: each measures a quantity that varies
    smoothly in time, and each hands your computer nothing but a list of
    numbers taken at regular intervals. This chapter is about what survives
    that conversion, what gets lost, and what gets *disguised*.

    You will learn:

    - how sampling turns a continuous signal $x(t)$ into a sequence $x[n]$;
    - the Nyquist–Shannon sampling theorem and the Nyquist frequency;
    - why undersampling makes a high frequency masquerade as a low one
      (**aliasing**), and how to predict exactly which frequency it becomes;
    - how a properly sampled signal can be reconstructed from its samples.

    Every figure on this page is live. Drag the underlined numbers in the
    text to change them, and the plots recompute in your browser.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 6.1 Sampling

    **Sampling** measures a continuous-time signal $x(t)$ every $T$ seconds,
    producing the discrete-time signal

    $$
    x[n] = x(nT), \qquad n \in \mathbb{Z}.
    $$

    The **sampling period** $T$ and the **sampling frequency** $f_s$ are
    reciprocals: $f_s = 1/T$, measured in samples per second (Hz). A clinical
    EEG system sampling at $f_s = 256$ Hz records one value every
    $T \approx 3.9$ ms.

    Between samples we know *nothing*. The central question of this chapter
    is: when is that ignorance harmless?

    ## 6.2 The Nyquist–Shannon sampling theorem

    A signal whose highest frequency component is $f_{\max}$ can be
    reconstructed **exactly** from its samples provided

    $$
    f_s > 2 f_{\max}.
    $$

    Two names come out of this inequality, and they are easy to mix up:

    - the **Nyquist rate** $2 f_{\max}$ is a property of the *signal*: the
      minimum sampling rate it requires;
    - the **Nyquist frequency** $f_s / 2$ is a property of the *sampler*: the
      highest frequency it can represent unambiguously.

    Anything above the Nyquist frequency does not simply disappear. It
    *folds back* into the band $[0, f_s/2]$ and impersonates a lower
    frequency. That impersonation is aliasing.
    """)
    return


@app.cell(hide_code=True)
def _():
    import matplotlib.pyplot as plt
    import numpy as np
    from wigglystuff import TangleSlider

    # Reference palette (validated categorical slots 1–3) plus text inks.
    SIGNAL = "#257de0"
    SAMPLES = "#f47230"
    ALIAS = "#00b894"
    INK = "#191919"
    MUTED = "#666666"
    GRID = "#e6e6e6"

    plt.rcParams.update(
        {
            "figure.dpi": 110,
            "axes.edgecolor": MUTED,
            "axes.labelcolor": INK,
            "axes.titlecolor": INK,
            "axes.titlesize": 11,
            "axes.titleweight": "bold",
            "axes.titlelocation": "left",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.color": GRID,
            "grid.linewidth": 0.8,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "legend.frameon": False,
            "lines.linewidth": 2,
        }
    )
    return ALIAS, MUTED, SAMPLES, SIGNAL, TangleSlider, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 6.3 Predicting the alias

    Sampling a sinusoid of frequency $f_0$ at rate $f_s$ gives

    $$
    x[n] = \sin\!\left(2\pi \frac{f_0}{f_s} n\right).
    $$

    Because $\sin$ is $2\pi$-periodic, adding any whole multiple $k f_s$ to
    $f_0$ produces *identical* samples: the sampler cannot tell $f_0$ from
    $f_0 - k f_s$. Choosing $k$ to land as close to zero as possible gives the
    frequency you actually observe:

    $$
    f_{\text{alias}} = \left|\, f_0 - k f_s \,\right|,
    \qquad k = \operatorname{round}\!\left(\frac{f_0}{f_s}\right).
    $$

    In code that is one line:
    """)
    return


@app.cell
def _(np):
    def alias_frequency(f0, fs):
        """Frequency (Hz) observed after sampling a tone at f0 with rate fs."""
        k = np.round(f0 / fs)
        return np.abs(f0 - k * fs)

    float(alias_frequency(50, 30))  # the classic example: 50 Hz sampled at 30 Hz
    return (alias_frequency,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 6.4 Aliasing explorer

    Drag the numbers below. The top plot shows the true signal, the samples
    the sampler actually records, and the **only** sinusoid below the Nyquist
    frequency that passes through all of them. The bottom plot is the
    *folding diagram*: every true frequency on the horizontal axis maps to an
    observed frequency on the vertical axis, zig-zagging between $0$ and
    $f_s/2$.
    """)
    return


@app.cell(hide_code=True)
def _(TangleSlider, mo):
    f0_slider = mo.ui.anywidget(
        TangleSlider(amount=50, min_value=1, max_value=120, step=1, suffix=" Hz", digits=0)
    )
    fs_slider = mo.ui.anywidget(
        TangleSlider(amount=30, min_value=5, max_value=300, step=1, suffix=" Hz", digits=0)
    )
    return f0_slider, fs_slider


@app.cell(hide_code=True)
def _(alias_frequency, f0_slider, fs_slider, mo):
    f0 = float(f0_slider.amount)
    fs = float(fs_slider.amount)
    f_alias = float(alias_frequency(f0, fs))
    nyquist = fs / 2

    if f0 < nyquist:
        verdict = mo.callout(
            mo.md(
                f"**No aliasing.** {f0:g} Hz is below the Nyquist frequency "
                f"{nyquist:g} Hz, so the samples pin down the original tone."
            ),
            kind="success",
        )
    elif f0 == nyquist:
        verdict = mo.callout(
            mo.md(
                f"**Right at the edge.** {f0:g} Hz equals the Nyquist frequency. "
                "The theorem needs a *strict* inequality: depending on phase, the "
                "samples may all land on zero crossings and the tone vanishes."
            ),
            kind="warn",
        )
    else:
        verdict = mo.callout(
            mo.md(
                f"**Aliased.** {f0:g} Hz is above the Nyquist frequency "
                f"{nyquist:g} Hz. The samples are indistinguishable from a "
                f"**{f_alias:g} Hz** tone. To capture {f0:g} Hz you need "
                f"$f_s > {2 * f0:g}$ Hz."
            ),
            kind="danger",
        )

    mo.vstack(
        [
            mo.md(
                f"A sine wave at {f0_slider} sampled at {fs_slider} "
                f"has a Nyquist frequency of **{nyquist:g} Hz** and is observed "
                f"at **{f_alias:g} Hz**."
            ),
            verdict,
        ]
    )
    return f0, f_alias, fs, nyquist


@app.cell(hide_code=True)
def _(ALIAS, MUTED, SAMPLES, SIGNAL, f0, f_alias, fs, np, nyquist, plt):
    duration = 0.25  # seconds shown in the time-domain panel
    t = np.linspace(0, duration, 4000)
    n = np.arange(0, np.floor(duration * fs) + 1)
    t_n = n / fs

    # The samples satisfy sin(2π f0 t_n) = sin(2π (f0 - k fs) t_n); the signed
    # alias keeps the phase right, so the curve passes through every sample.
    k = np.round(f0 / fs)
    signed_alias = f0 - k * fs

    fig, (ax_t, ax_f) = plt.subplots(
        2, 1, figsize=(8, 6.8), gridspec_kw={"height_ratios": [1.1, 1], "hspace": 0.8}
    )

    ax_t.plot(t, np.sin(2 * np.pi * f0 * t), color=SIGNAL, alpha=0.45, lw=1.5,
              label=f"true signal ({f0:g} Hz)")
    if f0 > nyquist:
        ax_t.plot(t, np.sin(2 * np.pi * signed_alias * t), color=ALIAS, ls="--",
                  label=f"what the samples show ({f_alias:g} Hz)")
    markerline, stemlines, baseline = ax_t.stem(t_n, np.sin(2 * np.pi * f0 * t_n))
    plt.setp(stemlines, color=SAMPLES, lw=1.2)
    plt.setp(markerline, color=SAMPLES, markersize=6, zorder=3)
    plt.setp(baseline, visible=False)
    markerline.set_label(f"samples ({fs:g} Hz)")
    ax_t.set(xlim=(0, duration), ylim=(-1.25, 1.25), xlabel="Time (s)", ylabel="Amplitude")
    ax_t.set_title("Time domain")
    ax_t.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=3, fontsize=9)

    f_max_axis = max(120.0, 1.1 * f0)
    f_true = np.linspace(0, f_max_axis, 2000)
    f_obs = np.abs(f_true - np.round(f_true / fs) * fs)
    ax_f.axvspan(0, nyquist, color=SIGNAL, alpha=0.06, lw=0)
    ax_f.plot(f_true, f_obs, color=MUTED, lw=1.5)
    ax_f.axvline(nyquist, color=MUTED, ls=":", lw=1)
    y_top = max(nyquist, 1) * 1.25
    ax_f.annotate(f"Nyquist {nyquist:g} Hz", (nyquist, y_top), xytext=(4, -4),
                  textcoords="offset points", va="top", fontsize=8, color=MUTED)
    ax_f.plot([f0, f0], [0, f_alias], color=ALIAS, ls="--", lw=1)
    ax_f.plot(f0, f_alias, "o", color=ALIAS, markersize=8, markeredgecolor="white",
              markeredgewidth=2, zorder=3)
    # Label on the side away from the rising edge of the fold to avoid the line.
    _left = (f0 % fs) <= nyquist
    ax_f.annotate(f"{f0:g} Hz → {f_alias:g} Hz", (f0, f_alias),
                  xytext=(-10, 6) if _left else (10, 6), textcoords="offset points",
                  ha="right" if _left else "left", fontsize=9)
    ax_f.set(xlim=(0, f_max_axis), ylim=(0, y_top),
             xlabel="True frequency (Hz)", ylabel="Observed frequency (Hz)")
    ax_f.set_title("Folding diagram (shaded: representable band)")

    fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Things to try:

    - Set the signal to **50 Hz** and slowly raise the sampling rate from
      30 Hz. Watch the alias climb, hit zero at $f_s = 50$ Hz (one sample per
      cycle: the signal looks constant), and disappear once $f_s > 100$ Hz.
    - Keep $f_s = 100$ Hz and sweep the signal from 1 to 120 Hz. The observed
      frequency rises, peaks at 50 Hz, then falls: that is the fold.
    - Find two different signal frequencies that produce the *same* samples.
      (Hint: 10 Hz and 90 Hz at $f_s = 100$ Hz.)

    ## 6.5 The original example

    The classic demonstration from the course's first edition compares the
    same 50 Hz tone sampled too slowly (30 Hz) and comfortably fast (200 Hz).
    With the formula above you can now predict the first panel before looking:
    $|50 - 2 \cdot 30| = 10$ Hz.
    """)
    return


@app.cell(hide_code=True)
def _(ALIAS, SAMPLES, SIGNAL, np, plt):
    def _panel(ax, fs_demo, title):
        t_dense = np.linspace(0, 1, 2000, endpoint=False)
        t_samp = np.arange(0, 1, 1 / fs_demo)
        ax.plot(t_dense, np.sin(2 * np.pi * 50 * t_dense), color=SIGNAL, alpha=0.35, lw=1)
        m, s, b = ax.stem(t_samp, np.sin(2 * np.pi * 50 * t_samp))
        plt.setp(s, color=SAMPLES, lw=1)
        plt.setp(m, color=SAMPLES, markersize=4)
        plt.setp(b, visible=False)
        ax.set(xlim=(0, 1), ylim=(-1.25, 1.25), ylabel="Amplitude")
        ax.set_title(title)
        return t_dense

    fig_demo, axes = plt.subplots(2, 1, figsize=(8, 4.8), sharex=True,
                                  gridspec_kw={"hspace": 0.45})
    _t = _panel(axes[0], 30, "50 Hz sampled at 30 Hz: aliased to 10 Hz")
    axes[0].plot(_t, np.sin(2 * np.pi * -10 * _t), color=ALIAS, ls="--",
                 label="10 Hz alias")
    axes[0].legend(loc="upper right", fontsize=9)
    _panel(axes[1], 200, "50 Hz sampled at 200 Hz: faithfully captured")
    axes[1].set_xlabel("Time (s)")
    fig_demo
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 6.6 Reconstruction

    If the theorem's condition holds, the original signal is recovered
    exactly by **Whittaker–Shannon (sinc) interpolation**: centre a sinc
    pulse on every sample, scale it by the sample value, and add them up:

    $$
    \hat{x}(t) = \sum_{n} x[n]\,\operatorname{sinc}\!\left(\frac{t - nT}{T}\right),
    \qquad \operatorname{sinc}(u) = \frac{\sin(\pi u)}{\pi u}.
    $$

    Each sinc is $1$ at its own sample and $0$ at every other sample, so the
    sum honours all the data, and between samples it fills in the unique
    curve containing no frequencies above $f_s/2$. Straight-line
    (linear) interpolation, by contrast, is what most plotting libraries do
    when they "connect the dots".
    """)
    return


@app.cell
def _(np):
    def sinc_reconstruct(t, t_n, x_n, fs):
        """Whittaker–Shannon interpolation of samples x_n taken at times t_n."""
        return x_n @ np.sinc((t[None, :] - t_n[:, None]) * fs)

    return (sinc_reconstruct,)


@app.cell(hide_code=True)
def _(TangleSlider, mo):
    rec_fs_slider = mo.ui.anywidget(
        TangleSlider(amount=40, min_value=4, max_value=120, step=1, suffix=" Hz", digits=0)
    )
    return (rec_fs_slider,)


@app.cell(hide_code=True)
def _(mo, rec_fs_slider):
    mo.md(
        f"The test signal below mixes a **5 Hz** and a **12 Hz** tone, so "
        f"$f_{{\\max}} = 12$ Hz and the Nyquist rate is 24 Hz. "
        f"Sample it at {rec_fs_slider} and compare the two reconstructions."
    )
    return


@app.cell(hide_code=True)
def _(ALIAS, MUTED, SAMPLES, SIGNAL, np, plt, rec_fs_slider, sinc_reconstruct):
    def test_signal(t):
        return np.sin(2 * np.pi * 5 * t) + 0.5 * np.sin(2 * np.pi * 12 * t + 0.7)

    rec_fs = float(rec_fs_slider.amount)
    # Sample a long record but only score the middle second, so the finite sum
    # (which truncates sinc tails at the record edges) doesn't dominate the error.
    t_n_rec = np.arange(-2, 3, 1 / rec_fs)
    x_n_rec = test_signal(t_n_rec)
    t_rec = np.linspace(0, 1, 1500)
    x_true = test_signal(t_rec)
    x_sinc = sinc_reconstruct(t_rec, t_n_rec, x_n_rec, rec_fs)
    x_lin = np.interp(t_rec, t_n_rec, x_n_rec)

    def rms(e):
        return float(np.sqrt(np.mean(e**2)))

    err_sinc, err_lin = rms(x_sinc - x_true), rms(x_lin - x_true)

    fig_rec, ax_rec = plt.subplots(figsize=(8, 3.6))
    ax_rec.plot(t_rec, x_true, color=SIGNAL, alpha=0.4, lw=4, label="true signal")
    ax_rec.plot(t_rec, x_lin, color=MUTED, lw=1.2, label=f"linear (RMS error {err_lin:.3f})")
    ax_rec.plot(t_rec, x_sinc, color=ALIAS, ls="--",
                label=f"sinc (RMS error {err_sinc:.3f})")
    _in = (t_n_rec >= 0) & (t_n_rec <= 1)
    ax_rec.plot(t_n_rec[_in], x_n_rec[_in], "o", color=SAMPLES, markersize=6,
                markeredgecolor="white", markeredgewidth=1.5, zorder=3,
                label=f"samples ({rec_fs:g} Hz)")
    ax_rec.set(xlim=(0, 1), ylim=(-2, 2), xlabel="Time (s)", ylabel="Amplitude")
    ax_rec.set_title(
        "Reconstruction above the Nyquist rate" if rec_fs > 24
        else "Reconstruction below the Nyquist rate: no method can recover the signal"
    )
    ax_rec.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=4, fontsize=8.5)
    fig_rec
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Notice three regimes as you lower the sampling rate:

    1. **Well above 24 Hz**: sinc reconstruction is essentially perfect;
       linear interpolation is close but visibly clips the peaks.
    2. **Just above 24 Hz**: linear interpolation falls apart; sinc still
       recovers the signal, because the theorem promises it can.
    3. **Below 24 Hz**: the 12 Hz component has aliased. The sinc
       reconstruction is a perfectly smooth, perfectly band-limited, and
       perfectly *wrong* signal. No interpolation scheme can undo aliasing
       after the fact.

    That last point is why real acquisition systems put an analog
    **anti-aliasing low-pass filter** in front of the sampler: it removes
    everything above $f_s/2$ *before* it has a chance to fold. We design such
    filters in Chapter 5.

    ## 6.7 Exercises

    1. **Sampling-rate sweep.** For a 7 Hz sine, sample at 5, 10, 14, 15, and
       50 Hz. Predict the observed frequency with `alias_frequency` before
       plotting, then check with the explorer above.
    2. **Two-tone aliasing.** Build a signal with components at 40 Hz and
       110 Hz and sample it at 150 Hz. Compute its FFT (Chapter 3) and
       identify which peak is real and which is an alias. Where does the
       110 Hz component land?
    3. **Reconstruction error.** Using `sinc_reconstruct` and `np.interp`,
       plot RMS reconstruction error against sampling rate from 10 to 120 Hz
       for the 5 + 12 Hz test signal. Where does each method's error curve
       bend, and why?
    4. **EEG at 128 Hz.** A consumer EEG headset samples at 128 Hz without an
       anti-aliasing filter. Mains interference at 50 Hz sits below the
       Nyquist frequency and stays at 50 Hz, but at what frequency does its
       100 Hz harmonic appear? Which EEG band does it contaminate?

    ## 6.8 Summary

    - Sampling at rate $f_s$ records $x[n] = x(n/f_s)$ and discards everything
      in between.
    - The **Nyquist–Shannon theorem**: a signal is exactly recoverable when
      $f_s > 2 f_{\max}$.
    - Frequencies above the Nyquist frequency $f_s/2$ **fold back**:
      $f_{\text{alias}} = |f_0 - \operatorname{round}(f_0/f_s)\,f_s|$.
    - **Sinc interpolation** reconstructs a properly sampled signal exactly;
      nothing reconstructs an aliased one, so aliasing must be prevented by
      filtering *before* sampling.

    Next, in Chapter 7, we look at signals whose frequency content changes
    over time, and the time–frequency tools built to analyse them.
    """)
    return


if __name__ == "__main__":
    app.run()
