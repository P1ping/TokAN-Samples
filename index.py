import inspect
import os
from pathlib import Path
import dominate
from dominate.tags import *
from dominate.util import raw

from templates import header, authors_row


def scroll_hint():
    """A subtle, muted hint to scroll horizontally."""
    p(
        raw("&#x2194; Scroll horizontally to explore additional columns."),
        cls="text-muted small mt-2 mb-0",
    )


# Where to save the generated file.
root_path = Path(inspect.getfile(inspect.currentframe())).parent
doc = dominate.document(title=None)

with doc.head:
    meta(charset="utf-8")
    meta(http_equiv="X-UA-Compatible", content="IE=edge")
    meta(name="viewport", content="width=device-width, initial-scale=1")
    title("Accent Normalization Demo")
    link(
        href="/TokAN-Samples/statics/bootstrap-5.2.3-dist/css/bootstrap.min.css",
        rel="stylesheet",
    )
    link(href="/TokAN-Samples/statics/my.css", rel="stylesheet")

with doc:
    # Title and Metadata:
    with div(cls="container").add(div(cls="row")):
        with div(cls="container pt-5 mt-5 shadow p-5 mb-5 bg-white rounded"):
            header(
                title="TokAN: Accent Normalization Using Self-Supervised Speech Tokens",
                sub="",
            )
            br()
            from abstract import section_abstract

            section_abstract()
            h3("System Overview")
            with figure(cls="text-center my-3"):
                img(
                    src="figures/pipeline.png",
                    alt="Overview of the TokAN pipeline.",
                    cls="img-fluid",
                    style="max-width: 95%; height: auto;",
                )
                figcaption(
                    raw(
                        "Overview of TokAN. "
                        "(a)&nbsp;The SSL tokenizer encodes L2-accented speech into discrete tokens via a jointly trained VQ codebook. "
                        "(b)&nbsp;The autoregressive token converter transforms L2-accented tokens into L1-accented ones. "
                        "(c)&nbsp;The speech synthesizer generates the Mel-spectrogram from the converted tokens, conditioned on the source speaker embedding and an optional total-duration constraint. "
                        "A pre-trained vocoder synthesizes the final waveform."
                    ),
                    cls="text-muted small mt-2",
                )
            p(
                "You can download all audio files on this page by cloning this",
                a(
                    "github repository",
                    href="https://github.com/P1ping/TokAN-Samples",
                ),
                ".",
                cls="lead",
            )

        with div(cls="container pt-5 mt-5 shadow p-5 mb-5 bg-white rounded"):
            from comparison_systems import get_table

            h3("General System Comparison")
            p(
                raw(
                    "Each column corresponds to a different speaker utterance and each row to a different system. "
                    "The <strong>Source</strong> row contains the original accented audio; "
                    "subsequent rows show the accent-normalized outputs of the compared systems. "
                    "<strong>TokAN-1</strong> and <strong>TokAN-2</strong> are the proposed token-based system after GRPO post-training; "
                    "<strong>Resynthesis</strong> is the TokAN tokenize-and-synthesize pipeline without conversion, included as a reference."
                ),
                cls="lead",
            )
            with div(cls="alert alert-light border py-2 px-3 mb-3"):
                p(
                    raw(
                        "<strong>Naming convention:</strong> "
                        "<strong>-1</strong>&nbsp;systems are <em>duration-free</em> (no total-duration constraint); "
                        "<strong>-2</strong>&nbsp;systems are <em>duration-controlled</em> (preserving the source total duration)."
                    ),
                    cls="mb-0",
                )
            get_table()
            scroll_hint()


        with div(cls="container pt-5 mt-5 shadow p-5 mb-5 bg-white rounded"):
            from comparison_long import get_table

            h3("Comparison on Long Samples")
            p(
                raw(
                    "In this panel, the testing samples are relatively long compared to the text, "
                    "due to accentedness and potential disfluencies."
                ),
                cls="lead",
            )
            get_table()
            scroll_hint()

        with div(cls="container pt-5 mt-5 shadow p-5 mb-5 bg-white rounded"):
            from comparison_scaling import get_table

            h3("Duration Control")
            p(
                raw(
                    "These samples are intended to check the influence of the duration condition. "
                    "The condition values are <strong>&times;0.5</strong>, <strong>&times;1.0</strong>, and <strong>&times;1.5</strong> of the source average duration. "
                    "The duration values are generated without post-processing scaling. "
                    "The samples were not deployed in the subjective evaluation."
                ),
                cls="lead",
            )
            get_table()
            scroll_hint()

with doc.footer:
    script(src="/TokAN-Samples/statics/jquery/jquery-3.7.1.slim.min.js")
    script(src="/TokAN-Samples/statics/bootstrap-5.2.3-dist/js/bootstrap.min.js")

# Script for accent-group filtering and single-audio playback:
doc.children.append(
    script(
        raw(
            """
    function filterAccent(tableId, accent, tabEl) {
        var container = document.getElementById(tableId);
        var cells = container.querySelectorAll('[data-accent]');
        cells.forEach(function(cell) {
            cell.style.display = (accent === 'all' || cell.dataset.accent === accent) ? '' : 'none';
        });
        var nav = tabEl.closest('.nav');
        nav.querySelectorAll('.nav-link').forEach(function(t) {
            t.classList.remove('active');
        });
        tabEl.classList.add('active');
    }

    document.addEventListener("DOMContentLoaded", function() {
        document.addEventListener("play", function(e) {
            if (e.target.tagName === "AUDIO") {
                var audios = document.querySelectorAll("audio");
                audios.forEach(function(audio) {
                    if (audio !== e.target) {
                        audio.pause();
                        audio.currentTime = 0;
                    }
                });
            }
        }, true);
    });
    """
        )
    )
)

with open(root_path / "index.html", "w") as index:
    index.write(doc.render())
