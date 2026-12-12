"""Run synthetic CPU checks against two reviewed public fork revisions."""

import argparse
import subprocess
import types
from pathlib import Path
from tempfile import TemporaryDirectory

import torch


SPIRAL_REVISION = "14e95960e15e7e7a0d271f4704b33038551d1a4a"
CGAN_REVISION = "5bdaa5d52b55501e6feb1765b6a146cc6e533b30"


def load_module(repo: Path, revision: str, filename: str, module_name: str):
    source = subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{revision}:{filename}"]
    )
    module = types.ModuleType(module_name)
    exec(compile(source, f"{revision}:{filename}", "exec"), vars(module))
    return module


class OffsetModel(torch.nn.Module):
    def __init__(self, offset: float, return_tuple: bool):
        super().__init__()
        self.offset = offset
        self.return_tuple = return_tuple

    def forward(self, vertices):
        reconstruction = vertices + vertices.new_tensor([self.offset, 0, 0])
        if self.return_tuple:
            return reconstruction, None, None
        return reconstruction


def check_spiral(repo: Path, scratch: Path):
    evaluator = load_module(repo, SPIRAL_REVISION, "reconstruction/train_eval.py", "evaluator")
    device = torch.device("cpu")
    vertices = torch.tensor([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
    batch = [types.SimpleNamespace(x=vertices, num_graphs=1)]
    stats = types.SimpleNamespace(
        mean=torch.tensor([0.25, 0.5, 0.75]),
        std=torch.tensor([2.0, 3.0, 4.0]),
    )
    for offset, expected in [(0.0, "0.000"), (0.001, "2.000")]:
        for return_tuple in [False, True]:
            evaluator.eval_error(OffsetModel(offset, return_tuple), batch, device, stats, scratch)
            line = (scratch / "euc_errors.txt").read_text().splitlines()[-1]
            mean_error = line.split("+", 1)[0].removeprefix("Error: ")
            assert mean_error == expected, (offset, return_tuple, line)
    print("SpiralNet++: zero and known offset passed for tensor and tuple outputs.")


def check_cgan(repo: Path):
    models = load_module(repo, CGAN_REVISION, "models.py", "conditional_models")
    torch.manual_seed(21)
    generator = models.Generator(noise_size=8, condition_size=4, hidden_dim=16).eval()
    discriminator = models.Discriminator(condition_size=4, hidden_dim=16).eval()
    with torch.no_grad():
        for batch_size in (1, 2):
            noise = torch.randn(batch_size, 8)
            condition = torch.randn(batch_size, 4)
            vertices = generator(noise, condition)
            scores = discriminator(vertices, condition)
            assert vertices.shape == (batch_size, models.NUM_VERTICES, 3)
            assert torch.isfinite(vertices).all()
            assert bool(((vertices >= -1) & (vertices <= 1)).all())
            expected_shape = torch.Size([]) if batch_size == 1 else torch.Size([2])
            assert scores.shape == expected_shape
            assert torch.isfinite(scores).all()
            assert bool(((scores >= 0) & (scores <= 1)).all())
    print("3D-CGAN: forward checks passed for batches of one and two.")
    print("A single-item batch returns a scalar discriminator score.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spiral_repo", type=Path)
    parser.add_argument("cgan_repo", type=Path)
    parser.add_argument("--scratch-root", type=Path, required=True)
    args = parser.parse_args()
    with TemporaryDirectory(dir=args.scratch_root) as directory:
        check_spiral(args.spiral_repo, Path(directory))
    check_cgan(args.cgan_repo)


if __name__ == "__main__":
    main()
