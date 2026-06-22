from dominate.tags import *
from dominate.util import raw


def section_abstract():
    h3("Abstract")
    p(
        raw(
            """
            Accent normalization (AN) seeks to convert non-native (L2) accented speech into standard (L1) speech while preserving speaker identity. The current techniques either require naturally recorded parallel L1&ndash;L2 speech for training, or suffer from quality degradation when supervised by synthesized targets.
            In this paper, we present <strong>TokAN</strong>, a token-based accent normalization framework that operates on self-supervised discrete speech tokens extracted from a L1&ndash;L2 jointly trained vector-quantization (VQ) tokenizer, without the need of synthetic supervisory speech.
            An autoregressive encoder-decoder model performs token-to-token conversion, translating L2-accented token sequences into the tokens of standard voice. We also introduce reinforcement learning (RL) post-training based on Group Relative Policy Optimization (GRPO), using word error rate and accent classifier confidence as complementary rewards.
            A non-autoregressive flow-matching synthesizer recovers the Mel-spectrogram from the converted tokens, conditioned on the source speaker embedding.
            We also develop a flow-matching duration predictor that supports total-duration-aware synthesis, making TokAN applicable to duration-critical tasks such as voice dubbing and live casting.
            Experiments on seven English accents demonstrate that TokAN reduced the word error rate from 12.40% to 9.89% after supervised fine-tuning, and further to 9.23% after RL post-training, consistently outperforming frame-to-frame, direct flow-matching, and prompt-based token-conversion baselines in terms of accent reduction and intelligibility.
            """
        ),
        _class="lead",
    )
