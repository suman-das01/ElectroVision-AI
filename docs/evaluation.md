# Evaluating predictions

Choose a small balanced set of labeled product images. Keep alternate views of one device in the same split. Include cluttered backgrounds and low-light examples. Record the expected class before running inference.

For each image record the predicted category, score, caption errors and latency. Compare exact category matches divided by labeled images within each class. Report failed uploads separately. For optional brand extraction, distinguish unreadable labels from incorrect guesses. Keep a separate cold-start timing for model loading.

From the repository root run `python -m unittest discover -s tools` for offline checks and `python tools/check_api.py` against a running backend. Neither command measures model quality.
