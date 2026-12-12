# The prompt behind XCM Ink

[中文原文](#中文原文) · [English translation](#english-translation) · [Project overview](README.md)

This is the opening request, with headings and paragraph breaks added for readability.
The Bilibili link goes to the same video without the sharing parameters.
Later decisions, including the use of a locally supplied clip and an instrumental score,
are described in the [production guide](docs/production.md).

## 中文原文

### 想做什么

刚刚GPT-6.3 Astra发布了，听说评价很好啊，目前算得上世界最强模型。那么我希望你来给我露一手。

这个任务很简单，就是用纯代码复刻一段约30秒的动效视频，是熊出没2026年大电影《年年有熊》中的一个水墨风格的动画片段。由官号发布的B站视频链接在这里：

[【用水墨风的方式打开《熊出没·年年有熊》，水墨一晕，全是东方浪漫~】](https://www.bilibili.com/video/BV1Y3PXz8EB2/)

你可以打开看看，也可以想办法把它下载到本地，反正你要有办法逐帧分析、仔细研究整个视频的内容，并使用你的多模态能力分析它的画面、音频之类的元素，而不只是在浏览器里播放一下。

我们的任务就是在我给你的这个空文件夹内搭建完整的项目脚手架，然后用纯代码制作的方式尽可能复刻整个视频，就是尽你最大努力做到和原视频一样。最后我希望得到一段时长、画面和分辨率都与原视频一致的翻版视频，最好让我一眼看不出太大区别，这样才算成功。

### 本机环境与制作工具

我给你打开了完全访问权限，你也有很多内置插件、工具、Skills之类的，都可以自由使用。反正只要为了达到理想效果，你可以使用一切合法合规的手段。

我希望你先完整检查一下本机的环境和视频制作相关工具链之类的，判断是否足以支持整个视频的制作。如果缺失了哪些重要依赖、工具或配置什么的，或者它们版本过旧的话，你可以考虑直接自己安装或升级版本，或者向我提出授权。总之不要因为可能的环境缺陷而降低最终视频的实现标准，而是要让目标视觉效果来决定当前需要的环境配置和工具栈等。

其次，由于本机的资源相对有限，只有8GB不到的显存，所以我希望你把整个制作流程在本机上安排得尽量可行、现实一些，哪怕渲染得慢一点、花的时间长一点，也要保证最终视觉质量要和在另一台更强机器上做出来的不会有太大差距。

### 开源与版本管理

然后，这是一个开源代码的项目，我希望你在制作过程中积极使用git/gh等工具，分段执行commit，让整个仓库的代码提交和版本管理有条有理，方便日后回溯和外部访客查看，而不要等到全部做完后再执行一个巨大的commit。

然后远端GitHub仓库我也建好了，等全部做完以后就直接推送到这个公开仓库即可：[https://github.com/earthwalker17/xcm-ink.git](https://github.com/earthwalker17/xcm-ink.git)

### 版权与发布

关于原视频的版权问题，我希望你谨慎处理。要说明相关视频元素的版权均属于方特动画，本视频只是一次AI模型使用代码进行的动效复刻尝试，主要目的还是测试AI模型能力而非剽窃或侵权。反正要把版权声明做清楚。而且我不打算在任何国内平台发布这条视频，可能只在外网几个平台（YouTube、X、Reddit等）发布，所以限制应该相对小一些。

### 配乐与字幕

然后除了视频画面，它的背景音乐我也希望你使用代码生成，同样尽量复刻原视频中的BGM。但是它原视频是有人声旁白的，这里我们就不需要了，把旁白去掉，只保留屏幕上的中文字幕即可。如果可以的话，我希望你在下面再加上英文翻译字幕，照顾一下国外观众。

### 计划与自主执行

我先给你开了计划模式，所以关于具体技术方案以及工作量如何安排、分几个阶段、如何使用sub-agents之类的，我希望你都在计划中写清楚。如果碰到哪些确实需要我参与决策、你实在拿不准的问题，就向我提问，其他时候你就自行做出合理且安全的决定即可。最终我希望你能尽量自主地完成整个视频的从头到尾制作，而不需要我做过多干预或进行太多人为输入。

### 迭代与交接

按照我以往的经验，像这种以视觉效果为主要目标的任务，第一轮直出不一定能达到理想效果，这时候可能就需要反复迭代以逼近目标。我希望你也采取这种工作方式，自行迭代优化。就是每一版完成后，把它和原画面进行仔细的视觉比对，找出问题和差距在哪里，然后继续开启下一轮优化，不断地向目标逼近，直到你认为满意的、可以交付的程度。

这期间要善用sub-agents分担具体的底层实现工作，保持主agent的上下文干净、简洁、高效，而不要被太多低级信息占用。如果最后在一个session内的上下文负担实在太重、不适合继续推进的话，你就在一个合适的地方暂停工作，写下一个明确的handoff，并向我汇报当前成果。然后由我来在本项目中新开一个session推进后续工作。

总之你要能保证整个项目的工作安排能够顺利地、没有太大负担地、始终保持高质量地推进到最后，而不要出现在中间卡死或做出太多无用功的情况。

### 语言

最后，你跟我正常交流、回复就用中文，但是具体代码和文档什么的都用英文写，因为我主要面向的还是国外开发者社区。

---

## English translation

### What I want to make

GPT-6.3 Astra just came out. I've heard great things about it, and it might well be the most capable model in the world right now. So let's see what you can do.

The task is simple. Use code alone to recreate about 30 seconds of animation. It's an ink-wash sequence from the 2026 movie *Boonie Bears: The Hidden Protector* (《熊出没·年年有熊》). Here's the video the official account posted on Bilibili.

[Experience *Boonie Bears: The Hidden Protector* in ink wash. As the ink blooms, the romance of the East unfolds.](https://www.bilibili.com/video/BV1Y3PXz8EB2/)

You can open it and take a look, or find a way to download it locally. Either way, you need a way to go through the whole video frame by frame and study it closely. Use your multimodal capabilities to analyze the visuals, audio, and other elements. Just playing it in a browser won't be enough.

Our task is to set up the entire project from scratch in the empty folder I've given you, then use code alone to recreate the full video as faithfully as you possibly can. I want a version that matches the original in duration, visuals, and resolution. Ideally, I should barely be able to tell the difference at a glance. That's what I'd call a success.

### Local setup and production tools

I've given you full access. You also have plenty of built-in plugins, tools, Skills, and so on. Feel free to use all of them. You can use any lawful method that complies with the applicable rules to get the result we're after.

First, give this machine and its video production tools a thorough check. See whether you have everything you need to make the whole video. If any important dependencies, tools, or settings are missing or out of date, you can install or upgrade what you need yourself, or ask me for permission. Don't lower the bar for the finished video just because there might be gaps in the current setup. Let the visual result we're aiming for determine the configuration and tools you need.

This machine has fairly limited resources, with less than 8 GB of video memory. Please keep the entire workflow practical and realistic for this hardware. I'm fine with slower rendering and a longer production time as long as the final image quality comes close to what you'd get on a more powerful machine.

### Open source and version control

This is an open-source project. Make active use of Git, the GitHub CLI (`gh`), and similar tools throughout production. Commit the work in stages so the history stays organized and easy for me to revisit and for visitors to explore. Don't wait until everything is done and make one giant commit.

I've already created the remote GitHub repository. Once everything is finished, push directly to this public repo.

[https://github.com/earthwalker17/xcm-ink.git](https://github.com/earthwalker17/xcm-ink.git)

### Copyright and publication

Please handle the original video's copyright carefully. Make it clear that Fantawild Animation owns the rights to the relevant video elements. This is an experiment in having an AI model recreate animation with code. My main goal is to test the model's capabilities. I have no intention of plagiarizing anyone's work or infringing anyone's rights. In any case, make the copyright notice clear. I don't plan to post the video on any platforms in China. I might only share it on a few international platforms such as YouTube, X, and Reddit, so I expect the restrictions might be somewhat lighter.

### Music and subtitles

I'd also like you to generate the background music with code and get as close as you can to the music in the original video. The original has spoken narration, which we don't need here. Leave out the narration and keep the Chinese subtitles on screen. If possible, add English subtitles below them for viewers abroad.

### Planning and working independently

I've put you in Plan Mode to start. Please spell out the technical approach, how you'll divide up the work, how many stages you'll need, and how you'll use sub-agents. Ask me when you're genuinely unsure about something that needs my input. Otherwise, make reasonable, safe decisions on your own. Ultimately, I'd like you to handle production from start to finish as independently as possible, with very little intervention or manual input from me.

### Iteration and handoff

In my experience, when the visuals are the main goal, the first attempt doesn't always get you where you want to be. It can take several rounds of refinement. I'd like you to work that way too. After each version, compare it closely with the original footage, identify the problems and remaining differences, then start the next round of improvements. Keep getting closer until you're satisfied that it's ready to deliver.

Make good use of sub-agents for the low-level implementation work. Keep the main agent's context lean, clear, and efficient so it doesn't fill up with too many small details. If the context gets too heavy to continue productively in one session, pause at a sensible point, write a clear handoff, and tell me what you've accomplished so far. I'll then start a new session in this project to carry on with the work.

In short, organize the project so it can move smoothly all the way to the finish, keeping the workload manageable and the quality consistently high. Avoid getting stuck halfway through or spending too much time on work that doesn't help.

### Language

Finally, use Chinese when talking to me and replying to my messages. Write the code, documentation, and related project materials in English, since I'm mainly targeting the international developer community.
