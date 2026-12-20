"""Small CPU exercises, no framework or external data. See VALIDATION.md."""
import json
import math
import os
from pathlib import Path
import random

out = Path(os.environ["RESEARCH_OUTPUT"])
cfg = json.loads(Path(os.environ["RESEARCH_CONFIG"]).read_text())


def deals(n, seed):
    # One-card four-player round. First bidder leads, every player must play.
    rng = random.Random(seed)
    for _ in range(n):
        *players, turned = rng.sample(range(32), 5)
        lead, trump = players[0] // 8, turned // 8

        def strength(card):
            suit, rank = divmod(card, 8)
            return (suit == trump, suit == lead, rank)

        win = int(max(players, key=strength) == players[0])
        yield [1., players[0] % 8 / 7, float(lead == trump), turned % 8 / 7], win


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def bidding():
    rng = random.Random(cfg["seed"])
    hidden = [[rng.uniform(-1, 1) for _ in range(4)] for _ in range(cfg["hidden"])]
    weights = [rng.uniform(-1, 1) for _ in range(len(hidden) + 1 if hidden else 4)]

    def forward(x):
        features = [1.] + [math.tanh(dot(x, row)) for row in hidden] if hidden else x
        return features, sigmoid(dot(features, weights))

    train = list(deals(500, 101))
    for _ in range(10):
        rng.shuffle(train)
        for x, y in train:
            features, p = forward(x)
            step = 0.06 * (y - p)
            for i, row in enumerate(hidden, 1):
                delta = step * weights[i] * (1 - features[i] ** 2)
                for j, v in enumerate(x):
                    row[j] += delta * v
            for j, v in enumerate(features):
                weights[j] += step * v
    predictions = [(forward(x)[1], y) for x, y in deals(300, 202)]
    (out / "predictions.json").write_text(json.dumps(predictions))
    return {"log_loss": -sum(math.log(p if y else 1 - p) for p, y in predictions) / len(predictions),
            "correct_bid": sum((p >= .5) == y for p, y in predictions) / len(predictions)}


def bandit():
    # One-step matching game. Learn rewards by action against a constant opponent.
    rng = random.Random(cfg["seed"])
    q = [0., 0.]
    for _ in range(500):
        action = rng.randrange(2) if rng.random() < .15 else int(q[1] > q[0])
        reward = 1 if action == 0 else -1
        q[action] += .1 * (reward - q[action])
    frozen = int(q[1] > q[0])
    opponents = {"constant": [0] * 100, "alternating": [0, 1] * 50,
                 "biased_random": [int(rng.random() < .9) for _ in range(100)]}
    return {name: sum(frozen == move for move in moves) / len(moves)
            for name, moves in opponents.items()}


metrics = bidding() if cfg["game"] == "whist" else bandit()
(out / "result.json").write_text(json.dumps({"metrics": metrics}))
