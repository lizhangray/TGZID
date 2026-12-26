<h1 align="center">TGZID</h1>
<p align="center">
  <strong>Text-Guided Zero-Shot Image Dehazing</strong><br>
  IEEE International Conference on Multimedia and Expo (ICME 2026)
</p>
<p align="center">
  Zhanglu Chen · Zhan Li · Feng Zhang · Cheng Li · Yixuan Tang · Liangda Fang · Xiaoxi Ren · Ruijin Guan
</p>
<p align="center">
  <a href="https://doi.org/10.1109/ICME66108.2026.11791524">Paper</a> ·
  <a href="#visual-examples">Examples</a> ·
  <a href="#download-results">Downloads</a> ·
  <a href="#environment">Setup</a> ·
  <a href="#quick-test">Quick test</a> ·
  <a href="#citation">BibTeX</a>
</p>

TGZID removes haze from a single image without a paired training dataset. It uses CLIP to compare the restored image with descriptions of hazy and clear scenes. The network combines visual features at multiple scales to estimate how much light reaches the camera. TGZID then uses this transmission map and an estimate of atmospheric light to recover the scene.

## Visual examples

Click an image to open the original file, or select **GT** to view the clear reference. The HSTS and SOTS outputs are slightly smaller because the model center-crops image dimensions to multiples of 32.

<table>
  <thead>
    <tr><th>Dataset</th><th width="43%">Hazy input</th><th width="43%">TGZID output</th></tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><strong>SOTS<br>Outdoor</strong><br><a href="assets/SOTS/gt/0001.png">GT</a></td>
      <td><a href="assets/SOTS/input/0001_0.8_0.2.jpg"><img src="assets/SOTS/input/0001_0.8_0.2.jpg" width="100%" alt="Apartment buildings and a distant skyline before dehazing"></a></td>
      <td><a href="assets/SOTS/output/0000.png"><img src="assets/SOTS/output/0000.png" width="100%" alt="Apartment buildings and a distant skyline after dehazing with TGZID"></a></td>
    </tr>
    <tr>
      <td align="center"><strong>HSTS</strong><br><a href="assets/HSTS/gt/4184.jpg">GT</a></td>
      <td><a href="assets/HSTS/input/4184.jpg"><img src="assets/HSTS/input/4184.jpg" width="100%" alt="Stadium, flags and trees before dehazing"></a></td>
      <td><a href="assets/HSTS/output/4184.png"><img src="assets/HSTS/output/4184.png" width="100%" alt="Stadium, flags and trees after dehazing with TGZID"></a></td>
    </tr>
    <tr>
      <td align="center"><strong>Fattal’s</strong></td>
      <td><a href="assets/Fattal/input/dubai_input.png"><img src="assets/Fattal/input/dubai_input.png" width="100%" alt="Aerial view of Dubai before dehazing"></a></td>
      <td><a href="assets/Fattal/output/dubai_input.jpg"><img src="assets/Fattal/output/dubai_input.jpg" width="100%" alt="Aerial view of Dubai after dehazing with TGZID"></a></td>
    </tr>
    <tr>
      <td align="center"><strong>SateHaze1K<br>Thin</strong><br><a href="assets/SateHaze_thin/gt/%2823%29.png">GT</a></td>
      <td><a href="assets/SateHaze_thin/input/%2823%29.png"><img src="assets/SateHaze_thin/input/%2823%29.png" width="100%" alt="Satellite view of rooftops and a running track before dehazing"></a></td>
      <td><a href="assets/SateHaze_thin/output/%2823%29.png"><img src="assets/SateHaze_thin/output/%2823%29.png" width="100%" alt="Satellite view of rooftops and a running track after dehazing with TGZID"></a></td>
    </tr>
    <tr>
      <td align="center"><strong>SateHaze1K<br>Moderate</strong><br><a href="assets/SateHaze_moderate/gt/%2844%29.png">GT</a></td>
      <td><a href="assets/SateHaze_moderate/input/%2844%29.png"><img src="assets/SateHaze_moderate/input/%2844%29.png" width="100%" alt="Satellite view of fields and greenhouses before dehazing"></a></td>
      <td><a href="assets/SateHaze_moderate/output/%2844%29.png"><img src="assets/SateHaze_moderate/output/%2844%29.png" width="100%" alt="Satellite view of fields and greenhouses after dehazing with TGZID"></a></td>
    </tr>
  </tbody>
</table>

## Download results

The release includes **632 dehazed images**. Open a link and enter the access code if prompted. The counts below exclude ground truth (GT) images.

| Dataset | Outputs | Download | Access code | Contents |
| --- | ---: | --- | :---: | --- |
| HSTS · synthetic | 10 | [Baidu Netdisk](https://pan.baidu.com/s/1AimYK7S5gIEHsIG08DDCww?pwd=deim) | `deim` | `HSTS_Result/outputs/` and `GT/` |
| SOTS · outdoor | 500 | [Baidu Netdisk](https://pan.baidu.com/s/1PFspl7rc97x4Pc-XA-VeEQ?pwd=fpr9) | `fpr9` | `SOTS_Result/ouputs/` and `GT/` |
| SateHaze1K | 90 | [Baidu Netdisk](https://pan.baidu.com/s/1AAajVNr__h8hSxZS2Q1cMQ?pwd=x4qa) | `x4qa` | `SateHaze_thin/` and `SateHaze_moderate/`, 45 each |
| Fattal’s · real scenes | 32 | [Baidu Netdisk](https://pan.baidu.com/s/1mdwWT9RAZ22vQzomI13mDQ?pwd=siyw) | `siyw` | `Fattal's_Result/` |

The SOTS result folder is spelled `ouputs` in the release. The Fattal’s JPEGs retain the `_input` suffix from the source filenames. They are dehazed outputs.

For the hazy inputs, see [RESIDE Standard](https://sites.google.com/view/reside-dehaze-datasets/reside-standard) for HSTS and SOTS, and [SateHaze1K on Kaggle](https://www.kaggle.com/datasets/xuxingxing233/satehaze1k) for satellite imagery. The [Dubai input](assets/Fattal/input/dubai_input.png) is included for a test without GT.

## Environment

Use Linux, Python 3.9 and an NVIDIA GPU with a CUDA 11.7-compatible driver. Run the following commands in Bash. The version pins below target the [public implementation](https://github.com/lizhangray/TGZID/tree/81042dead11e2007d2a9863f56658f92ad6b7c19).

```bash
git clone https://github.com/lizhangray/TGZID.git
cd TGZID
conda create -n tgzid python=3.9 -y
conda activate tgzid

python -m pip install torch==1.13.1+cu117 torchvision==0.14.1+cu117 \
  --extra-index-url https://download.pytorch.org/whl/cu117
python -m pip install numpy==1.20.3 scipy==1.7.1 scikit-image==0.18.3 \
  Pillow==8.4.0 matplotlib==3.4.3 opencv-contrib-python==4.11.0.86 \
  einops==0.8.0 ftfy==6.1.1 regex==2021.8.3 tqdm==4.67.1 \
  setuptools==58.0.4 packaging==21.0

python -c "import torch; from cv2.ximgproc import guidedFilter; print(torch.cuda.get_device_name(0))"
```

Use the contrib build of OpenCV for `guidedFilter`. The paired evaluation code uses the `multichannel` argument from scikit-image 0.18.3.

### CLIP weights

Run this once from the repository root. The bundled CLIP downloader retrieves the two [OpenAI CLIP checkpoints](https://github.com/openai/CLIP/blob/main/clip/clip.py) and verifies their SHA-256 checksums. If you already have the files, place them in `clip_model/`.

```bash
mkdir -p clip_model log
python - <<'PY'
from CLIP import clip

for name in ("RN50", "ViT-B/32"):
    print(clip._download(clip._MODELS[name], "clip_model"))
PY
```

## Directory structure

Keep the downloaded results separate from `data/`. The scripts read hazy images and, for paired evaluation, their corresponding clear references.

```text
TGZID/
├── assets/                       # Original files shown above
├── CLIP/                         # CLIP implementation and tokenizer
├── clip_model/
│   ├── RN50.pt
│   └── ViT-B-32.pt
├── data/
│   ├── HSTS/
│   │   ├── synthetic/4184.jpg
│   │   └── original/4184.jpg
│   ├── SOTS_outdoor/
│   │   ├── synthetic/0000.jpg
│   │   └── original/0000.jpg
│   ├── SateHaze_thin/
│   │   ├── input/23-inputs.png
│   │   └── target/23-targets.png
│   ├── SateHaze_moderate/
│   │   ├── input/44-inputs.png
│   │   └── target/44-targets.png
│   └── Fattal/
│       └── synthetic/dubai_input.png
├── net/                          # Dehazing network and feature encoder
├── utils/                        # Image I/O and evaluation
├── clip_score.py
├── prompts.py
├── niqe_pris_params.npz
├── options.py
├── dehazing.py                   # Paired evaluation
├── RW_dehazing.py                # Real images without GT
├── log/
└── output/                       # Created at runtime
```

- **HSTS and SOTS Outdoor** use matching `.jpg` names in `synthetic/` and `original/`. When preparing raw SOTS data, match each hazy filename to its GT by the ID before the first underscore. Give each pair a unique shared filename. For example, `0001_0.8_0.2.jpg` and `0001.png` correspond to release ID `0000`.
- **SateHaze1K** uses a shared ID followed by `-inputs.png` and `-targets.png`. For a split with `hazy/(44).png` and `GT/(44).png`, copy them to `input/44-inputs.png` and `target/44-targets.png`.
- **Fattal’s** requires only hazy PNG files in `synthetic/`.

## Quick test

Start with a fresh clone and the two checkpoints. This example runs three optimization steps on the included HSTS pair to check the installation.

```bash
mkdir -p data/HSTS/synthetic data/HSTS/original log
cp -n assets/HSTS/input/4184.jpg data/HSTS/synthetic/
cp -n assets/HSTS/gt/4184.jpg data/HSTS/original/
python dehazing.py --datasets HSTS --name demo --num_iter 3 --cuda 0
```

Open `output/HSTS/demo/4184_final.jpg` to inspect the result. A three-step test checks that the pipeline runs. Use the full iteration budget for evaluation.

To test a real image without GT, use the Dubai example.

```bash
mkdir -p data/Fattal/synthetic
cp -n assets/Fattal/input/dubai_input.png data/Fattal/synthetic/
python RW_dehazing.py --datasets Fattal --name dubai --num_iter 3 --cuda 0
```

## Run the benchmarks

> **Evaluation note**  
> The public scripts use fixed image counts for averages. In particular, `dehazing.py` sets `img_num = 50` for SOTS Outdoor. For the full 500-image split, set it to `500` or replace the fixed count with `len(glob.glob(hazy_add))` just before the image loop. Check that the count is positive. Ignore aggregate scores from single-image tests.

Populate the folders above, then run the command for the desired dataset. The public scripts default to 252 iterations per image and a learning rate of 0.001. Use `--num_iter` and `--learning_rate` to change them.

```bash
python dehazing.py --datasets HSTS              --name hsts
python dehazing.py --datasets SOTS_outdoor      --name outdoor
python dehazing.py --datasets SateHaze_thin     --name thin
python dehazing.py --datasets SateHaze_moderate --name moderate
python RW_dehazing.py --datasets Fattal         --name fattal
```

Images are written to `output/<dataset>/<name>/`. Per-run logs go to `log/`. Choose a new `--name` for each run.

| Output suffix | Selection rule |
| --- | --- |
| `_final.jpg` | Last iteration |
| `_PSNR.jpg` and `_SSIM.jpg` | Highest PSNR or SSIM against GT, selected independently |
| `_niqe.jpg` | Lowest NIQE on real images |

The paired script also uses PSNR history to decide when to refresh text prompts. Use `RW_dehazing.py` for inference without a reference image.

## Citation

```bibtex
@inproceedings{chen2026tgzid,
  title     = {Text-Guided Zero-Shot Image Dehazing},
  author    = {Chen, Zhanglu and Li, Zhan and Zhang, Feng and Li, Cheng and
               Tang, Yixuan and Fang, Liangda and Ren, Xiaoxi and Guan, Ruijin},
  booktitle = {2026 IEEE International Conference on Multimedia and Expo (ICME)},
  year      = {2026},
  doi       = {10.1109/ICME66108.2026.11791524}
}
```
