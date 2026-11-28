"""支持 ``python -m wordwrap`` 直接运行。"""

import sys

from wordwrap.cli import main

if __name__ == "__main__":
    sys.exit(main())
