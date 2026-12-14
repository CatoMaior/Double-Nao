# Double-Nao

Choregraphe and Python project for the **NAO** humanoid robot featuring graph-based indoor navigation, guard patrol scheduling, user reminders, and email notifications.

## Features

- **Indoor Navigation (`Codice/behavior_1/nao.py`)**: Converts 2D grid coordinates to graph nodes and reconstructs shortest paths using a precomputed predecessor matrix (`NaoClass`).
- **Patrol & Reminders**: Configurable guard schedule (`guardSchedule.dat`), reminder list (`reminders.dat`), initial position (`initialPosition.dat`), and room legend (`legenda.dat`).
- **Email Alerts**: Sends notifications via SMTP using credentials configured in `Codice/behavior_1/mailCredentials.dat`.
- **Choregraphe Behavior (`Codice/DoubleNao.pml`)**: Visual behavior flow (`behavior.xar`), dialogue topics (`ExampleDialog/`), and Italian localization (`translations/translation_it_IT.ts`).

## Architecture & Maps

| Environment Map | Graph Representation | `NaoClass` Overview |
|:---:|:---:|:---:|
| ![Environment Map](assets/mappagrande.png) | ![Navigation Graph](assets/grafo.png) | ![NaoClass](assets/myNaoClass.png) |

## Documentation

Full project report (Italian): [`Relazione_DoubleNao.pdf`](Relazione_DoubleNao.pdf)

## Setup

1. Open `Codice/DoubleNao.pml` in Aldebaran/SoftBank **Choregraphe**.
2. Replace the placeholder values in `Codice/behavior_1/mailCredentials.dat` (and the SMTP server parameter in `behavior.xar`) with your own mail configuration before deploying to the robot.
