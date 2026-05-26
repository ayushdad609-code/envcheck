import urllib.request
import base64

# A valid tiny 1x1 transparent GIF
gif_base64 = "R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
gif_bytes = base64.b64decode(gif_base64)

with open("/root/envcheck/docs/demo.gif", "wb") as f:
    f.write(gif_bytes)
