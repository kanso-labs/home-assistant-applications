# Home Assistant Application: llama.cpp

[llama.cpp](https://github.com/ggml-org/llama.cpp) runs language models on
ordinary computers. This application runs its server, `llama-server`, so that
Home Assistant's voice assistants, or anything else that speaks the OpenAI API,
can use a model on your own machine. Nothing said to it is sent anywhere.

**It runs one model, on the processor.** It does not use a GPU, does not switch
between models by itself, and does not understand images or speech: Home
Assistant turns speech into text and text into speech with other applications,
such as Whisper and Piper.

**This application is new and has not yet run on a real Home Assistant.** What
it still has to show there is that the chat page works through ingress, that
Home Assistant's llama.cpp integration connects to it and turns devices on, and
that a first download and a stop behave under Supervisor as they do in the
tests.

## Installation

1. Add this repository to your Home Assistant instance.
2. Install the "llama.cpp" application.
3. Check that the machine has room for the model. The default one is a 2.7 GB
   download, needs about 6 GB free on the disk to start it, and takes about 5 GB
   of memory. See Choosing a model below.
4. Start it, and follow the **Log** tab.
5. Connect Home Assistant to it, as described below.

**The first start downloads the model**, which takes from minutes to hours
depending on your connection. The log says what is being downloaded, how large
it is and how far it has got, and the application shows as starting until the
model is loaded. A download that is interrupted, by a restart or by the
connection, carries on from where it stopped. Later starts use the model already
there and ask Hugging Face for nothing.

## Configuration

| Option               | Default                          | What it sets                                                                                 |
| -------------------- | -------------------------------- | -------------------------------------------------------------------------------------------- |
| Model                | `unsloth/Qwen3.5-4B-GGUF:Q4_K_M` | The model to download, as `repository:quantization`                                          |
| Model file           | none                             | A `.gguf` file of your own, used instead of Model                                            |
| Hugging Face token   | none                             | For a model whose page asks you to sign in                                                   |
| Delete unused models | off                              | Deletes earlier models once the current one is here                                          |
| Context size         | `8192`                           | How many tokens one request can use, its answer included                                     |
| Reasoning            | `off`                            | Whether the model thinks before it answers, unless a request or the chat page says otherwise |
| Parallel requests    | `1`                              | How many requests are answered at the same time                                              |
| Threads              | automatic                        | How many processor threads to use                                                            |
| Prompt cache         | `1024`                           | MB of memory for prompts already read, and up to twice that of disk                          |
| Unload after         | never                            | Minutes without a request before the model's memory is freed                                 |
| API key              | none                             | The key every request has to carry                                                           |
| Extra arguments      | none                             | Anything else to pass to `llama-server`                                                      |
| Log level            | `info`                           | `error`, `warning`, `info` or `debug`                                                        |

A setting that cannot work stops the application, with the reason in the log.

**Model** is the name of a Hugging Face repository with GGUF files in it, and
which of them after the colon. Without the colon it is `Q4_K_M`, or the closest
thing to it the repository has. If nothing there matches, the log lists the
files. See Choosing a model.

**Hugging Face token** is needed only when the model's page asks you to sign in
or to accept its terms. Accept them there first, then create a token with read
access under your account's **Access Tokens**. It is sent to Hugging Face alone,
and never logged.

**Context size** is what the instructions, the devices, the tools, the
conversation so far and the answer have to fit in. Home Assistant sends every
device it exposes with every sentence, so a home with a few hundred of them can
need more than the default. A request that does not fit fails with an error that
names the context size. A larger one takes more memory, in proportion.

**Reasoning** is off because a voice assistant is waited for. With it on, a
model writes hundreds of words to itself before the first word of an answer,
which on a processor can take a minute or more. `auto` leaves the choice to the
model's own template, which for most reasoning models means on. The chat page
has a setting of its own beside the model's name, and thinks unless that is off,
whatever this option says.

**Parallel requests** is one because two answers at once each run at half the
speed. The others wait their turn. Each one more takes the memory of another
whole context.

**Threads** is best left empty. llama.cpp uses one for each physical core, and
more than that is usually slower. Set a lower number to leave cores free for the
rest of the machine.

**Prompt cache** is what makes the second question fast. Reading the
instructions and the device list is most of the work of a short command, and the
cache keeps them read, for the next request that starts the same way. When the
application stops, the cache is written to disk, and the first request after a
restart uses it. Up to twice the size set here is used on the disk. `0` turns
off both. Keeping it on disk is an experimental feature of llama.cpp.

**Unload after** gives the memory back while nobody is asking. The next request
then waits for the model to be read from the disk again, which takes from
seconds on an SSD to minutes on an SD card. Home Assistant can give up on a
request that takes too long.

**API key** should be long and random, 32 characters or more, since nothing
limits how often one can be guessed. It cannot have a comma or a space, or start
with a double quote. It is worth setting even with the port closed, if other
applications you do not fully trust run on the same Home Assistant, and has to
be set before opening the port. This application never logs it. `llama-server`
by itself would log the last four characters of a key, and is started in a way
that makes it log only that there is one.

**Extra arguments** is an escape hatch, and unsupported. It is split as a shell
would split it, quotes included, and passed to `llama-server` after everything
the options above set, so it also overrides them.
[llama-server's documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
lists what there is. Do not put a secret in it, since `llama-server` can repeat
an argument in its log.

Turn on **Watchdog** on the application's Info tab to have Home Assistant
restart llama.cpp when it stops answering, not only when it exits. The image
asks `llama-server` for its `/health` every 30 seconds, and three failures in a
row count as a hang. A first start is given a day to download and load the model
before a failure counts. It is off by default.

## Choosing a model

Any GGUF model that llama.cpp supports works, and
[Hugging Face lists them](https://huggingface.co/models?library=gguf). To
control devices, a model has to be good at **calling tools**, which most small
ones are not. Home Assistant publishes
[measurements of how well models control a home](https://github.com/allenporter/home-assistant-datasets/tree/main/reports).

The default, Qwen3.5 4B at `Q4_K_M`, does 81% of the tasks in the Assist test
there. Of the small models measured, one does better, and it is more than twice
the size. It is published under the Apache 2.0 licence, and understands many
languages.

**The quantization** is how far a model has been compressed. `Q4_K_M` is the
usual choice. Lower numbers are smaller and make more mistakes, and higher ones
are larger, slower and only a little better.

**The memory a model takes is about the size of its file**, plus its context and
the prompt cache. Measured with this application, on an amd64 machine held to
four threads:

| Model                | Context size | After one question | After 30 different ones |
| -------------------- | ------------ | ------------------ | ----------------------- |
| Qwen3.5 4B, `Q4_K_M` | `8192`       | 4.3 GB             | 5.2 GB at most          |
| Qwen3.5 4B, `Q4_K_M` | `16384`      | 5.0 GB             | not measured            |

It stops growing once the prompt cache is full, which here took five questions
with a different device list each. Part of it is the model's file as Linux keeps
it in memory, which it can take back: 3.1 GB of the 5.2 GB was not.

**For any other model, read the start of the log.** At each start it adds up the
model, its context and the full prompt cache, as "In all", and compares them
with the memory available. Allow about 0.5 GB more than it says: it said 4.7 GB
for the first row above, which reached 5.2 GB. The total is known only once the
model is downloaded; before that, the log gives the size of its file. **If they
do not fit, it warns and starts anyway**, and what most likely happens is that
Linux kills `llama-server` for running the machine out of memory, and possibly
other applications with it. The application then stops, and the log says so.
Choose a smaller model, or lower the context size, the parallel requests or the
prompt cache. The context is llama.cpp's own estimate, and grows with both the
context size and the parallel requests: for the default model, 131072 tokens
take about 5 GB.

**On a slow processor, reading is what takes the time.** The instructions and
the device list of a home are thousands of tokens, and a small computer reads
them in the tens of tokens a second, so the first answer can take minutes. In
the same measurement, a home of 100 devices was 2,800 tokens. The first question
took 83 seconds to read, and the next one, with the devices already in the
prompt cache, took one. Exposing fewer devices helps as much as a smaller model
does.

### A model of your own

To use a `.gguf` file you already have, or one Hugging Face does not have, copy
it into `app_configs/2dd33fbd_llama-cpp` on the host, which exists once the
application has started. The Samba share application has it inside its
`app_configs` share, and Studio Code Server under `/addon_configs`, the older
name of `app_configs`. Then put the file's name in **Model file**. For a model
split into parts, copy all of them and name the first.

## Connecting Home Assistant

Home Assistant 2026.8 and later have a
[llama.cpp integration](https://www.home-assistant.io/integrations/llama_cpp/).
Once the application's log says `model loaded`:

1. Go to **Settings → Devices & services → Add integration**, and choose
   **llama.cpp**.
2. Fill in the server:

   | Field   | Value                                                 |
   | ------- | ----------------------------------------------------- |
   | URL     | `http://2dd33fbd-llama-cpp:8080/v1`                   |
   | API key | The one in this application's options, or leave empty |

3. Choose the model. There is one, named after its file, such as
   `Qwen3.5-4B-Q4_K_M`.
4. In the conversation agent it creates, choose **Device control** under **AI
   tools** if it should control devices.
5. Under **Settings → Voice assistants**, choose it as an assistant's
   conversation agent.

`2dd33fbd` is Home Assistant's name for this repository when it was added by the
address in the README. One added with a trailing slash or `.git` gets another
prefix, shown as **Hostname** on the application's **Info** tab. The name
resolves only while the application is running.

The model's name changes when you change the model, and Home Assistant remembers
the old one. `llama-server` answers whatever name it is asked for, so nothing
breaks, but reconfigure the integration's agent to show the new one.

Anything else that speaks the OpenAI API connects the same way, with that URL
and any key if none is set.

**To make answers fast**, expose only the devices you talk about, and keep
anything that changes, such as the time or a sensor's value, out of the
beginning of the agent's instructions. The cache holds as far as two prompts are
the same, so what changes early makes everything after it be read again.

## How fast it is

Every answer reports how long it took, under `timings`. From the Terminal & SSH
application:

```shell
curl -s http://2dd33fbd-llama-cpp:8080/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"messages": [{"role": "user", "content": "Name three colours."}]}' \
  | jq .timings
```

Add `-H 'Authorization: Bearer <your key>'` if you set one. What matters in it:

| Field                  | What it is                                                    |
| ---------------------- | ------------------------------------------------------------- |
| `cache_n`              | Tokens of the prompt that were already read, and cost nothing |
| `prompt_n`             | Tokens of the prompt that had to be read this time            |
| `prompt_per_second`    | How fast they were read                                       |
| `predicted_n`          | Tokens in the answer                                          |
| `predicted_per_second` | How fast the answer was written                               |

The wait before the first word is `prompt_n` divided by `prompt_per_second`. If
`cache_n` stays at 0 when the same thing is asked twice, something at the start
of the prompt is changing. The same numbers are in the log at `info`.

## Ingress

**Open Web UI** opens `llama-server`'s own chat page, through Home Assistant's
sign-in. It is there to try a model out: it does not see your devices, and its
conversations are kept in your browser. It asks for the API key if one is set.

`llama-server` only sends the page to a browser that accepts it compressed, and
ingress does not reliably pass that on, so nginx stands between the two, inside
the application only. Until `llama-server` starts, it says so instead of showing
an error. The page and what it asks go through it. Home Assistant's integration
and everything else that uses the API reach `llama-server` directly.

## Ports

| Port   | Default | What it is                                  |
| ------ | ------- | ------------------------------------------- |
| `8080` | closed  | The OpenAI API and the chat page, over HTTP |

Home Assistant and its applications reach `llama-server` with the port closed.
Open it only for something elsewhere on your network: **set an API key first**,
then set the port to `8080` in the **Configuration** tab, under **Network**. Two
applications cannot publish the same port, and Home Assistant reports the
conflict only when the second one starts, so choose another number if `8080` is
taken. The key and everything said travel unencrypted. Do not forward the port
from the internet.

## Storage

| Path                 | Access     | Holds                                                      |
| -------------------- | ---------- | ---------------------------------------------------------- |
| `/data/models`       | read/write | The models downloaded from Hugging Face                    |
| `/data/prompt-cache` | read/write | The prompt cache, written when the application stops       |
| `/config`            | read only  | A model of your own, from `app_configs/2dd33fbd_llama-cpp` |

Models stay across restarts and updates. A model you change away from stays too,
so that changing back needs no download. The log says how much space the unused
ones take, and **Delete unused models** deletes them. Uninstalling the
application deletes them all.

A download is not started unless it leaves 1 GB free on the disk, and room for
twice the prompt cache. Where there is no room, lowering **Prompt cache** can
make it. If something else fills the disk meanwhile, the download stops and the
unfinished file is deleted. A finished model is only deleted by **Delete unused
models**, which does it before a download only when that makes the new model
fit, and otherwise once the new one is here.

A download is checked against the hash Hugging Face lists. One that arrives
broken twice is not tried again, so that a failing machine does not download it
for ever. To try again, choose another model and start the application, which
can be stopped at once, and then choose the first one again. A download that
fails because of the connection is tried again on the next start.

**The saved prompt cache holds the text of recent prompts**, which includes the
names and states of your devices and what was said. It is readable only inside
this application. It is held to the **Prompt cache** option, and can pass it by
one file, so up to twice, while a new one is being written. An update to
llama.cpp starts it empty. Setting that to `0` deletes it.

## Backups

Backups leave out the models, the prompt cache and any `.gguf` file in the
application's folder. A model is gigabytes in every backup, and a download away.
After a restore, the first start downloads the model again. **Keep a copy of a
model of your own**, since a restore does not bring it back.

The options are in the backup, and the API key and the Hugging Face token with
them.

## Updates

llama.cpp makes several builds a day, and publishes an image of about one. This
application takes one about once a month, since each update downloads the image
again and unloads the model. The downloaded model is kept.

## Support

Open an issue on the
[issue tracker](https://github.com/kanso-labs/home-assistant-applications/issues).

For questions about llama.cpp itself rather than this packaging, see
[its documentation](https://github.com/ggml-org/llama.cpp/tree/master/docs) and
[its repository](https://github.com/ggml-org/llama.cpp).

## Credits

This packaging is new, and its shape follows the ClamAV application in this
repository, which also starts from the image its upstream publishes.

llama.cpp is developed by [its authors](https://github.com/ggml-org/llama.cpp)
and is licensed under the MIT licence. The icon and the logo are llama.cpp's
own, from [ggml-org/llama-brand](https://github.com/ggml-org/llama-brand),
resized. They are licensed under CC BY-NC 4.0, with permission to use them to
refer to llama.cpp. This application is not affiliated with or endorsed by
ggml-org.

This application adds [nginx](https://nginx.org/) for ingress.

Models are not part of this application. Each has its own licence, on its page.
