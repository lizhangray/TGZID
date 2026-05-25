# TGZID: Text-Guided Zero-Shot Image Dehazing

## ICME 2026

### Usage

```bash
python dehazing.py
python RW_dehazing.py
```

Configure training parameters in `options.py`.

### Requirements

- PyTorch
- CLIP (ViT-B/32)
- OpenCV
- scikit-image
- numpy

### Citation

If you find this work useful, please cite:

```
@article{TGZID2026,
  title={Text-Guided Zero-Shot Image Dehazing},
  author={},
  booktitle={ICME 2026},
  year={2026}
}
```

### Example

<div align=center>
<center class="half">
    <img src="fig3.png" width="400" height="300"/>
    <img src="fig7.png" width="400" height="300"/>
</center>
</div>

### License


> **Abstract:** *Zero-shot dehazing directly utilizes the input image without external datasets, offering a promising solution for real-world applications. The main challenge is extracting sufficient information from a hazy image, as haze significantly covers visual details. To address this issue, we propose a text-guided zero-shot image dehazing (TGZID) network, which is trained using only one hazy image and guided by haze-aware textual descriptions through self-supervised learning. A vision-language contrastive learning module aligns image and text representations in a multimodal embedding space. Positive (haze-free) and negative (hazy) descriptions are selected via a random sample screening algorithm. To better leverage multimodal semantic information, we further design a text-guided multiscale feature enhancement module, which incorporates edge attention blocks to refine feature fusion. To our knowledge, our approach is the first to implement vision-language guidance for zero-shot image dehazing. Extensive experiments demonstrate that our approach outperforms several state-of-the-art methods. The code is available at https://github.com/lizhangray/TGZID.*






