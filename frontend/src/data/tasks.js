/**
 * Pixel Lab — Task Definitions
 * Central source of truth for all 8 processing tasks.
 */

export const tasks = [
  {
    id: 1,
    slug: 'color-processing',
    title: 'Color Processing',
    shortTitle: 'RGB & Grayscale',
    description: 'Separate RGB channels and convert images to weighted grayscale using perceptual luminance coefficients.',
    icon: '🎨',
    category: 'Color',
    formula: 'Gray = 0.299 × R + 0.587 × G + 0.114 × B',
    formulaLatex: 'Y = 0.299R + 0.587G + 0.114B',
    whyItMatters: 'Color channel separation is fundamental to understanding how digital images encode information. Weighted grayscale conversion preserves perceptual brightness, matching how the human eye perceives different wavelengths of light.',
    introduction: 'Digital images store color as three separate channels — Red, Green, and Blue. Each pixel combines these three intensity values to produce millions of possible colors. Separating channels reveals how each contributes to the final image, while grayscale conversion reduces color information to a single luminance value using scientifically-calibrated weights.',
    formulaExplanation: 'The ITU-R BT.601 standard defines these weights based on human vision sensitivity: green contributes most (58.7%) because our eyes are most sensitive to it, red contributes 29.9%, and blue only 11.4%. Simple averaging would produce unnaturally dark or bright results.',
    parameters: [
      {
        name: 'operation',
        label: 'Operation Mode',
        type: 'select',
        options: ['Weighted Grayscale', 'Red Channel', 'Green Channel', 'Blue Channel', 'Separate Channels'],
        default: 'Weighted Grayscale'
      }
    ],
    operations: ['RGB Channel Separation', 'Weighted Grayscale'],
  },
  {
    id: 2,
    slug: 'arithmetic-operations',
    title: 'Arithmetic Operations',
    shortTitle: 'Arithmetic',
    description: 'Apply addition, subtraction, multiplication, and division to manipulate pixel brightness and contrast.',
    icon: '➕',
    category: 'Arithmetic',
    formula: 'Output = clip(Pixel ○ Value, 0, 255)',
    formulaLatex: 'I_{out} = \\text{clip}(I_{in} \\circ v,\\; 0,\\; 255)',
    whyItMatters: 'Arithmetic operations are the building blocks of all image adjustments. Brightness, contrast, exposure correction, and HDR tone mapping all rely on these fundamental pixel-level calculations.',
    introduction: 'Every pixel in an image is a number (0–255 for 8-bit images). By performing arithmetic operations on these values, we can systematically brighten, darken, increase contrast, or reduce intensity across the entire image. Clipping ensures results stay within the valid range.',
    formulaExplanation: 'Addition increases brightness by adding a constant to every pixel. Subtraction darkens. Multiplication scales contrast. Division reduces intensity. The clip function ensures no value falls below 0 (black) or exceeds 255 (white).',
    parameters: [
      { name: 'operation', type: 'select', options: ['Addition', 'Subtraction', 'Multiplication', 'Division'], default: 'Addition' },
      { name: 'value', type: 'number', default: 80, min: 0, max: 255, step: 1, label: 'Value' }
    ],
    operations: ['Addition', 'Subtraction', 'Multiplication', 'Division'],
  },
  {
    id: 3,
    slug: 'solarization',
    title: 'Solarization',
    shortTitle: 'Solarize',
    description: 'Invert pixel values below a threshold to create surreal, partially-negative artistic effects.',
    icon: '☀️',
    category: 'Artistic',
    formula: 'Output = 255 if Pixel < Threshold, else Pixel',
    formulaLatex: 'I_{out} = \\begin{cases} 255 & \\text{if } I_{in} < T \\\\ I_{in} & \\text{otherwise} \\end{cases}',
    whyItMatters: 'Solarization originated in darkroom photography when film was accidentally exposed to light during development. Understanding this technique reveals how threshold-based operations create dramatic visual transformations with simple conditional logic.',
    introduction: 'Solarization is a tone-reversal technique that dates back to analog photography. In digital processing, it applies a threshold: pixels below the threshold are replaced with a maximum value (255), creating a partial negative effect. The result is a surreal, high-contrast image with inverted shadows.',
    formulaExplanation: 'The algorithm compares each pixel to the threshold value (default 128, the midpoint). Pixels darker than the threshold are set to maximum brightness (255), while brighter pixels remain unchanged. This creates the characteristic solarized look.',
    parameters: [
      { name: 'threshold', type: 'range', default: 128, min: 0, max: 255, step: 1, label: 'Threshold' }
    ],
    operations: ['Solarize'],
  },
  {
    id: 4,
    slug: 'channel-elimination',
    title: 'Channel Elimination',
    shortTitle: 'Eliminate Channel',
    description: 'Remove individual color channels to visualize each channel\'s contribution to the image.',
    icon: '🔴',
    category: 'Color',
    formula: 'Channel[selected] = 0',
    formulaLatex: 'I_{c} = 0, \\quad c \\in \\{R, G, B\\}',
    whyItMatters: 'Removing a color channel reveals the hidden color relationships in an image. This technique is used in color correction, chroma keying (green screen), and understanding color space representations.',
    introduction: 'Every color image is a composite of three channels. By zeroing out one channel entirely, we can see what the image looks like without that color component. This helps understand color mixing, diagnose color balance issues, and create stylized color effects.',
    formulaExplanation: 'The selected channel (Red=0, Green=1, or Blue=2) is set to zero across every pixel in the image, while the other two channels remain unchanged. The resulting image shows only the contribution of the remaining channels.',
    parameters: [
      { name: 'channel', type: 'select', options: ['Red', 'Green', 'Blue'], default: 'Red' }
    ],
    operations: ['Eliminate Red', 'Eliminate Green', 'Eliminate Blue'],
  },
  {
    id: 5,
    slug: 'histogram-enhancement',
    title: 'Histogram Enhancement',
    shortTitle: 'Histogram',
    description: 'Stretch the image histogram to utilize the full dynamic range, improving contrast and visibility.',
    icon: '📊',
    category: 'Enhancement',
    formula: 'Output = (Pixel - min) × 255 / (max - min)',
    formulaLatex: 'I_{out} = \\frac{I_{in} - I_{min}}{I_{max} - I_{min}} \\times 255',
    whyItMatters: 'Histogram stretching is a cornerstone of image enhancement. It maximizes the use of the available dynamic range, bringing out details in underexposed or low-contrast images without any manual parameter tuning.',
    introduction: 'An image histogram shows the distribution of pixel intensities. When an image uses only a narrow range (e.g., 50–200 instead of 0–255), it appears flat and lacking in contrast. Histogram stretching linearly maps the existing range to the full 0–255 range, maximizing contrast.',
    formulaExplanation: 'The formula finds the minimum and maximum pixel values in the image, then linearly maps every pixel so that the minimum becomes 0 (black) and the maximum becomes 255 (white). All values in between are proportionally distributed.',
    parameters: [
      {
        name: 'mode',
        label: 'Stretching Mode',
        type: 'select',
        options: ['Per-Channel RGB (Recommended)', 'Global RGB (Standard)', 'Weighted Grayscale'],
        default: 'Per-Channel RGB (Recommended)'
      },
      {
        name: 'clip_percentile',
        label: 'Outlier Clip Margin (%)',
        type: 'range',
        default: 0.0,
        min: 0.0,
        max: 5.0,
        step: 0.5
      }
    ],
    operations: ['Histogram Stretching'],
  },
  {
    id: 6,
    slug: 'noise-reduction',
    title: 'Noise Reduction',
    shortTitle: 'Denoise',
    description: 'Add salt-and-pepper noise, apply median filtering, and calculate Signal-to-Noise Ratio from scratch.',
    icon: '🔇',
    category: 'Restoration',
    formula: 'SNR = 10 × log₁₀(Signal Power / Noise Power)',
    formulaLatex: 'SNR_{dB} = 10 \\cdot \\log_{10}\\left(\\frac{P_{signal}}{P_{noise}}\\right)',
    whyItMatters: 'Noise reduction is critical in medical imaging, satellite photography, and any scenario where sensor limitations introduce artifacts. Understanding SNR quantitatively is essential for evaluating denoising algorithm performance.',
    introduction: 'Image noise appears as random pixel variations that degrade quality. Salt-and-pepper noise creates isolated white and black pixels. The median filter — a non-linear filter that replaces each pixel with the median of its neighborhood — excels at removing this type of noise while preserving edges. The Signal-to-Noise Ratio (SNR) provides a quantitative measure of image quality.',
    formulaExplanation: 'Signal power is measured as the mean of squared original pixel values. Noise power is the mean squared difference between the original and noisy/filtered images. SNR in decibels (dB) uses a logarithmic scale where higher values indicate cleaner images. Comparing SNR before and after filtering quantifies improvement.',
    parameters: [
      { name: 'kernel_size', type: 'range', default: 3, min: 3, max: 9, step: 2, label: 'Median Kernel Size' }
    ],
    operations: ['Add Noise', 'Median Filter', 'SNR Calculation'],
  },
  {
    id: 7,
    slug: 'detail-enhancement',
    title: 'Detail Enhancement',
    shortTitle: 'Sharpen',
    description: 'Apply Gaussian blur followed by Laplacian sharpening to enhance fine details and textures.',
    icon: '🔍',
    category: 'Enhancement',
    formula: 'Sharpened = Blurred - Laplacian(Blurred)',
    formulaLatex: 'I_{sharp} = I_{blur} - \\nabla^2 I_{blur}',
    whyItMatters: 'Detail enhancement is used in scientific imaging, photography post-processing, and medical diagnostics to reveal fine structures. The Gaussian-Laplacian pipeline is a classical approach that balances noise suppression with edge emphasis.',
    introduction: 'This two-step process first applies Gaussian blur (a low-pass filter) to reduce noise, then uses the Laplacian operator (a second-derivative filter) to detect rapid intensity changes — edges and fine details. Subtracting the Laplacian from the blurred image amplifies these details.',
    formulaExplanation: 'Gaussian blur smooths the image using a bell-curve-shaped kernel controlled by sigma (σ). The Laplacian operator computes the second spatial derivative, highlighting regions of rapid intensity change. Subtracting the Laplacian from the blurred image adds back the detected edges, creating a sharpened result.',
    parameters: [
      {
        name: 'operation',
        label: 'Processing Mode',
        type: 'select',
        options: ['Gaussian Blur + Laplacian Sharpening', 'Gaussian Blur', 'Laplacian Sharpening'],
        default: 'Gaussian Blur + Laplacian Sharpening'
      },
      { name: 'sigma', type: 'range', default: 3, min: 0.5, max: 10, step: 0.5, label: 'Gaussian Sigma (σ)' }
    ],
    operations: ['Gaussian Blur', 'Laplacian Sharpening'],
  },
  {
    id: 8,
    slug: 'edge-detection',
    title: 'Edge Detection',
    shortTitle: 'Canny',
    description: 'Detect edges using the Canny algorithm — the gold standard in computer vision edge detection.',
    icon: '✏️',
    category: 'Detection',
    formula: 'Edges = Canny(Image, σ)',
    formulaLatex: 'E = \\text{Canny}(I, \\sigma)',
    whyItMatters: 'Edge detection is foundational to computer vision. Object recognition, autonomous driving, medical image segmentation, and augmented reality all rely on accurate edge maps. The Canny detector is valued for its optimal performance across multiple criteria.',
    introduction: 'The Canny edge detector is a multi-stage algorithm that produces clean, thin, well-localized edges. It applies Gaussian smoothing to reduce noise, computes intensity gradients, suppresses non-maximum responses to thin edges, and uses hysteresis thresholding to connect edge segments. The sigma parameter controls the scale of detected features.',
    formulaExplanation: 'The sigma (σ) parameter controls the Gaussian smoothing applied before gradient computation. A lower sigma detects fine, detailed edges but may include noise. A higher sigma smooths more aggressively, detecting only the most prominent edges. The default σ=1 provides a balanced detection.',
    parameters: [
      { name: 'sigma', type: 'range', default: 1, min: 0.1, max: 5, step: 0.1, label: 'Canny Sigma (σ)' }
    ],
    operations: ['Canny Edge Detection'],
  },
  {
    id: 9,
    slug: 'morphology-segmentation',
    title: 'Morphology & Segmentation',
    shortTitle: 'Morphology',
    description: 'Restore noisy, broken shapes with morphological operations and segment objects using Otsu thresholding.',
    icon: '🧩',
    category: 'Segmentation',
    formula: 'Restored = Close(Open(I, K_open), K_close) → Otsu',
    formulaLatex: 'I_{seg} = \\text{Otsu}\\big((I \\circ K_{open}) \\bullet K_{close}\\big)',
    whyItMatters: 'Real-world binary and grayscale masks often suffer from sensor speckles, internal pinholes, and broken object boundaries. Combining morphological restoration with Otsu thresholding and connected components cleanly isolates every object for measurement and recognition.',
    introduction: 'Morphological image processing probes shapes using a small structuring element (kernel). Opening (erosion followed by dilation) removes isolated bright background noise specks, while Closing (dilation followed by erosion) fills dark internal pinholes and bridges small cracks. After restoration, Otsu thresholding separates foreground objects from the background and connected-component labeling identifies each object.',
    formulaExplanation: 'An elliptical structuring element treats curved and angled boundaries uniformly without blocky corner artifacts. A 5×5 kernel eliminates 1–3 px background speckles during Opening, and a 7×7 kernel seals internal pinholes and 3 px cracks during Closing. Otsu thresholding then computes the optimal intensity threshold separating foreground from background.',
    parameters: [
      {
        name: 'operation',
        label: 'Morphological Pipeline',
        type: 'select',
        options: ['Opening + Closing', 'Opening', 'Closing', 'Erosion', 'Dilation'],
        default: 'Opening + Closing'
      },
      {
        name: 'kernel_shape',
        label: 'Kernel Shape',
        type: 'select',
        options: ['Ellipse', 'Rectangle', 'Cross'],
        default: 'Ellipse'
      },
      { name: 'open_size', type: 'range', default: 5, min: 3, max: 11, step: 2, label: 'Opening / Erosion Kernel Size' },
      { name: 'close_size', type: 'range', default: 7, min: 3, max: 15, step: 2, label: 'Closing / Dilation Kernel Size' },
      {
        name: 'polarity',
        label: 'Foreground Polarity',
        type: 'select',
        options: ['Bright Objects (Standard)', 'Dark Objects (Inverted)'],
        default: 'Bright Objects (Standard)'
      },
      {
        name: 'output_mode',
        label: 'Displayed Output',
        type: 'select',
        options: ['Restore & Segment (Colored)', 'Otsu Binary Mask', 'Morphological Restoration Only'],
        default: 'Restore & Segment (Colored)'
      }
    ],
    operations: ['Opening', 'Closing', 'Erosion', 'Dilation', 'Otsu Segmentation'],
  }
]

export const technologies = [
  {
    name: 'Vue.js',
    icon: '💚',
    role: 'Frontend Framework',
    description: 'Builds the entire user interface — navigation, pages, educational content, and the Studio workspace.'
  },
  {
    name: 'FastAPI',
    icon: '⚡',
    role: 'Backend Framework',
    description: 'Connects the Vue.js frontend with the Python processing core via a REST API.'
  },
  {
    name: 'Python',
    icon: '🐍',
    role: 'Processing Engine',
    description: 'Runs all image-processing algorithms, result analysis, and PDF report generation.'
  },
  {
    name: 'NumPy',
    icon: '🔢',
    role: 'Numerical Computing',
    description: 'Powers pixel-level arithmetic, grayscale conversion, solarization, and SNR calculations.'
  },
  {
    name: 'OpenCV',
    icon: '👁️',
    role: 'Computer Vision',
    description: 'Handles RGB channel separation using cv2.split with BGR-to-RGB awareness.'
  },
  {
    name: 'scikit-image',
    icon: '🖼️',
    role: 'Image Science',
    description: 'Provides median filtering, Gaussian blur, Laplacian sharpening, and Canny edge detection.'
  },
  {
    name: 'Pillow',
    icon: '🎨',
    role: 'Image I/O',
    description: 'Decodes and encodes uploaded images in multiple formats (PNG, JPG, BMP, TIFF).'
  },
  {
    name: 'Matplotlib',
    icon: '📊',
    role: 'Visualization & Reports',
    description: 'Generates histogram visualizations and branded PDF processing reports via PdfPages.'
  }
]

export function getTaskBySlug(slug) {
  return tasks.find(t => t.slug === slug) || null
}

export function getTaskById(id) {
  return tasks.find(t => t.id === id) || null
}
