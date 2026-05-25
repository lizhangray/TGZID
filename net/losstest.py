from torch import nn
import torch
from torchvision.transforms import Compose, Resize, InterpolationMode
img_resize = Compose([
    Resize((224, 224), interpolation=InterpolationMode.BICUBIC, antialias=True),
])

class L_clip_from_feature(nn.Module):
    def __init__(self, temp=100.):
        super(L_clip_from_feature, self).__init__()
        self.temp = temp
        for param in self.parameters():
            param.requires_grad = False

    def forward(self, model, x, text_inputs):
        img = img_resize(x)

        with torch.no_grad():
            image_features = model.encode_image(img)
            text_features = model.encode_text(text_inputs)

        image_features /= image_features.norm(dim=-1, keepdim=True)

        text_features /= text_features.norm(dim=-1, keepdim=True)

        similarity = (self.temp * image_features @ text_features.T).softmax(dim=-1)

        return 1 - similarity[0, 0]
