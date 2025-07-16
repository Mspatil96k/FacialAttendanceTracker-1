// Webcam utility functions for Facial Attendance System

class WebcamManager {
    constructor() {
        this.stream = null;
        this.video = null;
        this.canvas = null;
        this.context = null;
    }

    async initialize(videoElement, canvasElement) {
        this.video = videoElement;
        this.canvas = canvasElement;
        this.context = this.canvas.getContext('2d');
        
        // Set canvas dimensions to match video
        this.canvas.width = this.video.videoWidth || 640;
        this.canvas.height = this.video.videoHeight || 480;
    }

    async startCamera(constraints = { video: { width: 640, height: 480 } }) {
        try {
            this.stream = await navigator.mediaDevices.getUserMedia(constraints);
            this.video.srcObject = this.stream;
            
            return new Promise((resolve) => {
                this.video.onloadedmetadata = () => {
                    this.video.play();
                    this.canvas.width = this.video.videoWidth;
                    this.canvas.height = this.video.videoHeight;
                    resolve(true);
                };
            });
        } catch (error) {
            console.error('Error accessing camera:', error);
            throw new Error('Could not access camera. Please check permissions.');
        }
    }

    stopCamera() {
        if (this.stream) {
            this.stream.getTracks().forEach(track => track.stop());
            this.stream = null;
        }
        if (this.video) {
            this.video.srcObject = null;
        }
    }

    captureImage(format = 'image/jpeg', quality = 0.8) {
        if (!this.video || !this.canvas) {
            throw new Error('Webcam not initialized');
        }

        // Draw current video frame to canvas
        this.context.drawImage(this.video, 0, 0, this.canvas.width, this.canvas.height);
        
        // Return base64 encoded image
        return this.canvas.toDataURL(format, quality);
    }

    isSupported() {
        return !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia);
    }

    async getAvailableDevices() {
        try {
            const devices = await navigator.mediaDevices.enumerateDevices();
            return devices.filter(device => device.kind === 'videoinput');
        } catch (error) {
            console.error('Error getting devices:', error);
            return [];
        }
    }
}

// Face detection utility using basic image analysis
class FaceDetector {
    constructor() {
        this.minFaceSize = 100;
        this.maxFaceSize = 400;
    }

    // Simple face detection placeholder
    // In a real implementation, this would use a proper face detection library
    detectFace(imageData) {
        // This is a simplified version - actual implementation would use
        // computer vision libraries or browser APIs like FaceDetector
        return {
            detected: true,
            confidence: 0.8,
            bounds: {
                x: 200,
                y: 150,
                width: 200,
                height: 200
            }
        };
    }

    // Check if image quality is good enough for face recognition
    validateImageQuality(imageData) {
        return {
            valid: true,
            issues: [],
            score: 0.9
        };
    }
}

// Utility functions for common webcam operations
const WebcamUtils = {
    // Check browser compatibility
    checkBrowserSupport() {
        const unsupportedBrowser = !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia;
        
        if (unsupportedBrowser) {
            return {
                supported: false,
                message: 'Your browser does not support camera access. Please use a modern browser.'
            };
        }
        
        return { supported: true };
    },

    // Request camera permissions
    async requestPermissions() {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ video: true });
            stream.getTracks().forEach(track => track.stop());
            return true;
        } catch (error) {
            console.error('Permission denied:', error);
            return false;
        }
    },

    // Show status message
    showStatus(element, message, type = 'info') {
        if (!element) return;
        
        element.className = `alert alert-${type === 'error' ? 'danger' : type === 'success' ? 'success' : 'info'}`;
        element.textContent = message;
        element.style.display = 'block';
    },

    // Hide status message
    hideStatus(element) {
        if (element) {
            element.style.display = 'none';
        }
    },

    // Compress image data
    compressImage(imageData, quality = 0.8) {
        const canvas = document.createElement('canvas');
        const ctx = canvas.getContext('2d');
        const img = new Image();
        
        return new Promise((resolve) => {
            img.onload = () => {
                const maxWidth = 800;
                const maxHeight = 600;
                
                let { width, height } = img;
                
                // Calculate new dimensions
                if (width > height && width > maxWidth) {
                    height = (height * maxWidth) / width;
                    width = maxWidth;
                } else if (height > maxHeight) {
                    width = (width * maxHeight) / height;
                    height = maxHeight;
                }
                
                canvas.width = width;
                canvas.height = height;
                
                ctx.drawImage(img, 0, 0, width, height);
                resolve(canvas.toDataURL('image/jpeg', quality));
            };
            img.src = imageData;
        });
    },

    // Convert base64 to blob
    base64ToBlob(base64Data, contentType = 'image/jpeg') {
        const base64 = base64Data.split(',')[1];
        const binary = atob(base64);
        const array = [];
        
        for (let i = 0; i < binary.length; i++) {
            array.push(binary.charCodeAt(i));
        }
        
        return new Blob([new Uint8Array(array)], { type: contentType });
    }
};

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { WebcamManager, FaceDetector, WebcamUtils };
}

// Global availability check on page load
document.addEventListener('DOMContentLoaded', () => {
    const support = WebcamUtils.checkBrowserSupport();
    
    if (!support.supported) {
        console.warn('Webcam not supported:', support.message);
        
        // Show warning if there are webcam-related elements on the page
        const webcamElements = document.querySelectorAll('[data-requires-webcam]');
        webcamElements.forEach(element => {
            element.style.display = 'none';
        });
        
        // Show browser compatibility warning
        const warningElement = document.getElementById('browser-warning');
        if (warningElement) {
            warningElement.style.display = 'block';
            warningElement.innerHTML = `
                <div class="alert alert-warning">
                    <i class="fas fa-exclamation-triangle"></i>
                    ${support.message}
                </div>
            `;
        }
    }
});
