# Define the Flux model repository. It is recommended to use the black-forest-labs/FLUX.1-dev model, however Schnell can be used as well. These two run well on the CPU.
# Additionally, the Pro model can be used for API image generation, however this will incur additional costs, but is a good option if you can not run the Flux model on your GPU.
FLUX_REPO = "black-forest-labs/FLUX.1-dev"

# Define the quantization flag. This is used to quantize the model, and will reduce the model size and increase the inference speed.
# However, quantization takes a lot of RAM, and the execution time is dependent on the CPU speed.
# It is saved a global variable, and will not be reset between the iterations.
QUANTIZE = False