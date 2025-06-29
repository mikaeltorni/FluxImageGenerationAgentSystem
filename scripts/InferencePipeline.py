import torch
from optimum.quanto import freeze, qfloat8, quantize
from diffusers.pipelines.flux.pipeline_flux import FluxPipeline
from sd_embed.embedding_funcs import get_weighted_text_embeddings_flux1

from FluxImageGenerationAgentSystem.config.image_models_config import FLUX_REPO, QUANTIZE
# Global variable to store the quantized pipeline
global_quantized_pipe = None

class InferencePipeline:
    def __init__(self):
        global global_quantized_pipe
        if global_quantized_pipe is None:
            global_quantized_pipe = self.load_and_quantize_pipeline()
        self.pipe = global_quantized_pipe

    def load_and_quantize_pipeline(self):
        dtype = torch.bfloat16

        pipe = FluxPipeline.from_pretrained(
            pretrained_model_name_or_path=FLUX_REPO,
            torch_dtype=dtype
        )

        if QUANTIZE:
            weight_quant = qfloat8
            
            quantize(pipe.transformer, weights=weight_quant)
            freeze(pipe.transformer)

            quantize(pipe.text_encoder, weights=weight_quant)
            freeze(pipe.text_encoder)

            quantize(pipe.text_encoder_2, weights=weight_quant)
            freeze(pipe.text_encoder_2)

        pipe = pipe.to("cuda")
        return pipe

    @torch.inference_mode()
    def inference(self, prompt, num_inference_steps=4, guidance_scale=0.0, width=1024, height=1024, seed=None):
        prompt_embeds, pooled_prompt_embeds = get_weighted_text_embeddings_flux1(
            pipe=self.pipe,
            prompt=prompt
        )
        
        output = self.pipe(
            prompt_embeds=prompt_embeds, #.bfloat16(),
            pooled_prompt_embeds=pooled_prompt_embeds, #.bfloat16(),
            width=width,
            height=height,
            guidance_scale=guidance_scale,
            num_inference_steps=num_inference_steps,
            #generator=torch.Generator("cuda").manual_seed(seed)
            generator=torch.Generator().manual_seed(seed)
        )
        return output.images[0]