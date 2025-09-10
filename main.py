import flet as ft

def image_compressor(path, quality_value):

    from PIL import Image   
    image = Image.open(path)
    image = image.convert("RGB")
    
    # Save the image with reduced quality
    image.save(path[:path.rfind(".")] + "_compressed.jpg", quality = quality_value)


def main(page):

    pages = ['/main', '/about']

    files_dirs = []
    files_names = []
    files_sizes = []

    def file_size(size):

        size /= 1024
        size = round(size, 2)
        size_scale = "KB" if size == 1 else "KBs"

        if size >= 1000:
            size /= 1024
            size = round(size, 2)
            size_scale = "MB" if size == 1 else "MBs"

        if size >= 1000:
            size /= 1024
            size = round(size, 2)
            size_scale = "GB" if size == 1 else "GBs"

        return size, size_scale

    # Pick files dialog
    def pick_files_result(e: ft.FilePickerResultEvent):
        
        if e.files:

            page.window_height = 700

            files_names_sizes.value = ""

            files_dirs.clear()
            files_names.clear()
            files_sizes.clear()

            files_dirs.extend([f.path for f in e.files])
            files_names.extend([f.name for f in e.files])
            files_sizes.extend([f.size for f in e.files])

            # quality_picker_value.value = f"{files_names}\n{files_sizes}"

            for idx, file in enumerate(files_names):
                files_names_sizes.value += f"{file}     size: {file_size(files_sizes[idx])[0]} {file_size(files_sizes[idx])[1]}\n"

            progress_tracker.value = ""
            show_progress.value = 0.00

            progress_tracker.visible = False
            page.window.height = 700

            set_visible()

        page.update()

    def start_compressing(e):

        show_progress.visible = True
        progress_tracker.visible = True

        progress_increment = 1 / len(files_dirs)

        for path in files_dirs:
            image_compressor(path, int(quality_picker.value))
            show_progress.value += progress_increment
            progress_tracker.value = path[path.rfind("\\"):]
            page.update()

        show_progress.value = 100
        progress_tracker.value = "Done!"

        set_invisible()

        page.update()

    def set_visible():
        quality_picker.visible = True
        quality_picker_value.visible = True
        # show_progress.visible = True
        save_btn.visible = True
        page.update()
    
    def set_invisible():
        quality_picker.visible = False
        quality_picker_value.visible = False
        show_progress.visible = False
        save_btn.visible = False
        page.update()

    
    def show_quality_degree(e):
        quality_rate = str(int(quality_picker.value))
        quality_picker.label = quality_rate
        quality_picker_value.value = f"quality compression rate: {quality_rate}"
        page.update()

    def navigation(e):
        page.views.clear()

        if page.route == pages[0]:
            page.views.append(navigate['main'])
            if not files_dirs:
                page.window.width = 400
                page.window.height = 400
            else:
                page.window.width = 400
                page.window.height = 700
            
        
        else:
            page.views.append(navigate['about'])
            if page.window.width < 700 or page.window.height < 500:
                page.window.width = 700
                page.window.height = 500
            
            

        page.update()

    # def page_resize(e):
    #     me.width = page.window.width * .3
    #     me.height = page.window.height * .8
    #     about_me_text.scale = page.window.height * .26
    #     about_row.width = page.window.width
    #     about_row.height = page.window.height

    #     page.update()


    pick_files_dialog = ft.FilePicker(on_result=pick_files_result)
    files_names_sizes = ft.Text("", expand = True, height = 200, selectable = True)

    quality_picker = ft.Slider(min = 1, max = 100, divisions = 99, value = 75, label = "Choose compression degree", width = 500,
                               visible = False, on_change = show_quality_degree)
    quality_picker_value = ft.Text("quality compression rate: 75", visible = False)
    show_progress = ft.ProgressBar(value = 0.0, visible = False, width = 400)
    progress_tracker = ft.Text(expand = True)
    choose_files_btn = ft.ElevatedButton("Choose File(s)", height = 300, width = 400, icon = ft.icons.FILE_OPEN,
                                     on_click = lambda _: pick_files_dialog.pick_files(allow_multiple = True),
                                     style = ft.ButtonStyle(shape = ft.RoundedRectangleBorder(radius = 0)))
    save_btn = ft.ElevatedButton("start & save", on_click = start_compressing, visible = False, icon = ft.icons.SAVE)

    
    main_bar = ft.AppBar(actions = [ft.PopupMenuButton(items = [ft.PopupMenuItem(text = "About", on_click = lambda _: page.go(pages[1]))])], bgcolor = "#1282a2")

    about_bar = ft.AppBar(title = ft.Text("About Me"), actions = [ft.IconButton(icon = ft.icons.HOME, on_click = lambda _: page.go(pages[0]))], bgcolor = "#1282a2")

    # About Page
    img = 'https://drive.usercontent.google.com/download?id=1jX5QuiZ5e3qP7EG6gYQhSIxKJJdByeEm&export=download&authuser=0'
    me = ft.Image(src = img, width = 400, height = 500, expand = True)
   # me = ft.Container(image_src = img, width = 400, height = 500, expand = True)
    about_text = """
Hey there! 👋

I'm Mohammed Salman, a curious coder who loves building things just for the fun of it! I created this app to see if I could help people compress photos efficiently—and I'm excited to know if it works for you! 🚀

If you find a bug, have a suggestion, or just want to say hi, feel free to reach out at mohemmed.a.selman@gmail.com. Always happy to connect! 😊

Cheers,
Mohammed
    """
    about_me_text = ft.Text(about_text, width = 400, selectable = True, enable_interactive_selection = True, font_family = "Consolas", expand = True)
    # about_me_text.size = 12
    about_row = ft.Row([me, about_me_text], width = page.window.width, expand = True)
    test_btn = ft.ElevatedButton("HI")



    page.window.width = 400
    page.window.height = 400
    page.window.left = 420
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"
    page.bgcolor = "#1282a2"
    page.theme = ft.Theme("#1282a2")
    page.on_route_change = navigation
    page.title = "Photo Compressor"
    # page.on_resize = page_resize

    # hide all dialogs in overlay
    page.overlay.extend([pick_files_dialog])

    main_page_overlay = ft.Column([
        main_bar, choose_files_btn, files_names_sizes, quality_picker_value, quality_picker, show_progress, progress_tracker, save_btn
    ], expand = True, horizontal_alignment = "center")

    about_page_overlay = ft.Column([about_bar, about_row])

    navigate = {
        'main': ft.View(route = pages[0], controls = main_page_overlay.controls, horizontal_alignment = "center"),
        'about': ft.View(route = pages[1], controls = about_page_overlay.controls, bgcolor = "black")
    }


    page.views.clear()
    page.views.append(navigate['main'])
    page.update()


ft.app(target=main, assets_dir = "assets")