# Carla's Christmas card as a static web site, for the k8splay cluster
# (served at http://<pc>:666/xmas2026/ through Nginx Proxy Manager).
#
# 1. Export the web build from StoryFlow into build/web.
# 2. Build the image from the repo root, with build/web as the context:
#      docker build -t xmas2026:1 -f Dockerfile build/web
#    Use the next number (xmas2026:2, :3, ...) for each rebuild.
# 3. Set the same tag in k8splay's k8s/xmas2026/deployment.yaml and run
#    kubectl apply -k k8s from the k8splay folder.
#
# The nginx config isn't in the image: k8splay mounts its own default.conf
# (k8s/xmas2026/default.conf) over /etc/nginx/conf.d.
FROM nginx:1.30-alpine
COPY . /usr/share/nginx/html/
