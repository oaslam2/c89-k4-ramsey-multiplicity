# Does a better question selector benefit from more training?

Vouch Labs · December 26, 2026 · Separate internal replication

[Try the illustrative puzzle](https://genesis-one-question.oa236.chatgpt.site/) · [Original experiment](followup/README.md)

We repeated a small exploratory experiment with fresh seeds. Changing the information supplied to the learner helped it resolve **4,262 more decisions** on 32,768 synthetic tasks. The exact calculation still resolved 1,041 more than the revised learner. If the calculation is available and affordable, it remains the strongest choice here.

| Method | Familiar families | Held-out families | Total certified |
|---|---:|---:|---:|
| Earlier learner, four batches | 209,134 | 195,676 | 404,810 |
| Revised learner, final batch only | 209,715 | 197,311 | 407,026 |
| Revised learner, four batches | 210,855 | 198,217 | 409,072 |
| Exact expected coverage | 211,325 | 198,788 | 410,113 |

Source data appear below. Each column with one family group covers 393,216 possible decisions. Across both, 786,432 decisions were possible. A unanimous answer among all remaining rules counts as certified. Others count as abstentions. The true rule was available and every answer to a question was truthful.

## Why this matters

The revised learner gained 25,372 decisions and lost 21,110 relative to the earlier learner. It finished ahead in 52 of 64 training runs. Its mean paired gain was 0.130 decisions per task, with a 95% interval of 0.095 to 0.165 across training runs. The net gain on held-out rule families was 2,541. The rules were provided as candidates, so the learner did not have to invent them.

We deliberately supplied two features derived from the known exact calculation. This tests a human-designed change in representation. For the revised learner, using four batches instead of the last batch alone added 2,046 decisions. The four-batch learner had more training data. It cannot establish an advantage over an equally trained baseline using ordinary memory.

## How to check the numbers

After an initial 16-run exploration we fixed the comparisons and seed ranges for this separate repeat. We trained each of 64 learners independently, using four batches of 256 tasks each. Every method faced the same 256 familiar and 256 held-out tasks within a run. Each task allowed one question and had 24 target decisions. We kept the synthetic generator the same. The primary comparison was between the earlier and revised learners with equal training data, across both splits. The other comparisons are exploratory.

Each row below is one training run and one split. Sum each method column, or pair the two rows per run and divide their combined difference by 512. For the interval use the mean of those 64 differences plus or minus 1.99834 times their sample standard error. Gains and losses compare the revised four-batch method with the earlier four-batch method.

Vouch internally checked question choices and outputs using a second implementation. These aggregate counts support arithmetic checks. Independent reproduction of training remains open. The original 32-round study and the earlier comparison in the film are separate from this test. We trained the experimental question selectors. Foundation model weights and production services stayed unchanged.

| Run | Families | Earlier | Revised last | Revised all | Exact | Gained | Lost |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Familiar | 3312 | 3368 | 3384 | 3423 | 163 | 91 |
| 1 | Held out | 2899 | 2966 | 2952 | 2953 | 188 | 135 |
| 2 | Familiar | 3277 | 3262 | 3270 | 3282 | 172 | 179 |
| 2 | Held out | 3033 | 3138 | 3155 | 3170 | 298 | 176 |
| 3 | Familiar | 3204 | 3164 | 3210 | 3219 | 135 | 129 |
| 3 | Held out | 3179 | 3105 | 3184 | 3205 | 232 | 227 |
| 4 | Familiar | 3319 | 3337 | 3292 | 3356 | 189 | 216 |
| 4 | Held out | 3118 | 3098 | 3182 | 3156 | 229 | 165 |
| 5 | Familiar | 3199 | 3152 | 3152 | 3194 | 250 | 297 |
| 5 | Held out | 3164 | 3267 | 3306 | 3278 | 300 | 158 |
| 6 | Familiar | 3313 | 3383 | 3434 | 3376 | 334 | 213 |
| 6 | Held out | 3038 | 3107 | 3086 | 3110 | 261 | 213 |
| 7 | Familiar | 3438 | 3358 | 3382 | 3350 | 182 | 238 |
| 7 | Held out | 3075 | 3132 | 3098 | 3100 | 265 | 242 |
| 8 | Familiar | 3260 | 3271 | 3291 | 3303 | 168 | 137 |
| 8 | Held out | 2881 | 2894 | 2872 | 2894 | 139 | 148 |
| 9 | Familiar | 3333 | 3230 | 3293 | 3278 | 200 | 240 |
| 9 | Held out | 3229 | 3209 | 3182 | 3212 | 190 | 237 |
| 10 | Familiar | 3264 | 3281 | 3283 | 3301 | 88 | 69 |
| 10 | Held out | 2945 | 3011 | 3026 | 3038 | 253 | 172 |
| 11 | Familiar | 3253 | 3273 | 3347 | 3369 | 253 | 159 |
| 11 | Held out | 3138 | 3197 | 3217 | 3185 | 243 | 164 |
| 12 | Familiar | 3243 | 3310 | 3335 | 3328 | 272 | 180 |
| 12 | Held out | 2861 | 2922 | 2914 | 2922 | 227 | 174 |
| 13 | Familiar | 3391 | 3372 | 3377 | 3390 | 184 | 198 |
| 13 | Held out | 3242 | 3281 | 3254 | 3261 | 163 | 151 |
| 14 | Familiar | 3223 | 3256 | 3326 | 3274 | 252 | 149 |
| 14 | Held out | 3078 | 3107 | 3088 | 3118 | 156 | 146 |
| 15 | Familiar | 2983 | 3055 | 3031 | 3107 | 211 | 163 |
| 15 | Held out | 2893 | 3027 | 2969 | 3043 | 205 | 129 |
| 16 | Familiar | 3237 | 3284 | 3273 | 3273 | 165 | 129 |
| 16 | Held out | 3188 | 3166 | 3114 | 3214 | 161 | 235 |
| 17 | Familiar | 3263 | 3343 | 3303 | 3330 | 199 | 159 |
| 17 | Held out | 3028 | 3194 | 3171 | 3173 | 302 | 159 |
| 18 | Familiar | 3335 | 3314 | 3314 | 3329 | 178 | 199 |
| 18 | Held out | 3103 | 3121 | 3130 | 3142 | 218 | 191 |
| 19 | Familiar | 3289 | 3329 | 3349 | 3331 | 217 | 157 |
| 19 | Held out | 3179 | 3214 | 3225 | 3221 | 230 | 184 |
| 20 | Familiar | 3312 | 3387 | 3376 | 3357 | 247 | 183 |
| 20 | Held out | 3127 | 3172 | 3207 | 3221 | 265 | 185 |
| 21 | Familiar | 3336 | 3347 | 3364 | 3359 | 269 | 241 |
| 21 | Held out | 2988 | 3040 | 3030 | 3036 | 303 | 261 |
| 22 | Familiar | 3157 | 3161 | 3191 | 3105 | 101 | 67 |
| 22 | Held out | 2985 | 3041 | 3019 | 3047 | 62 | 28 |
| 23 | Familiar | 3243 | 3328 | 3339 | 3324 | 239 | 143 |
| 23 | Held out | 3008 | 3005 | 3004 | 3015 | 184 | 188 |
| 24 | Familiar | 3253 | 3274 | 3273 | 3331 | 113 | 93 |
| 24 | Held out | 3240 | 3266 | 3247 | 3261 | 185 | 178 |
| 25 | Familiar | 3223 | 3218 | 3276 | 3292 | 257 | 204 |
| 25 | Held out | 3182 | 3063 | 3101 | 3172 | 280 | 361 |
| 26 | Familiar | 3184 | 3209 | 3236 | 3280 | 316 | 264 |
| 26 | Held out | 3095 | 3175 | 3163 | 3140 | 303 | 235 |
| 27 | Familiar | 3264 | 3189 | 3244 | 3239 | 92 | 112 |
| 27 | Held out | 2981 | 2984 | 2988 | 3028 | 93 | 86 |
| 28 | Familiar | 3288 | 3277 | 3239 | 3280 | 188 | 237 |
| 28 | Held out | 2907 | 2962 | 3015 | 3039 | 271 | 163 |
| 29 | Familiar | 3451 | 3413 | 3507 | 3545 | 159 | 103 |
| 29 | Held out | 3190 | 3124 | 3211 | 3205 | 132 | 111 |
| 30 | Familiar | 3255 | 3248 | 3283 | 3296 | 125 | 97 |
| 30 | Held out | 2942 | 2939 | 2951 | 2979 | 157 | 148 |
| 31 | Familiar | 3280 | 3373 | 3366 | 3355 | 221 | 135 |
| 31 | Held out | 3126 | 3117 | 3186 | 3170 | 194 | 134 |
| 32 | Familiar | 3170 | 3207 | 3162 | 3187 | 167 | 175 |
| 32 | Held out | 3087 | 3058 | 3093 | 3141 | 215 | 209 |
| 33 | Familiar | 3425 | 3431 | 3415 | 3435 | 181 | 191 |
| 33 | Held out | 3026 | 3079 | 3067 | 3044 | 221 | 180 |
| 34 | Familiar | 3037 | 3083 | 3125 | 3069 | 307 | 219 |
| 34 | Held out | 3272 | 3275 | 3244 | 3248 | 197 | 225 |
| 35 | Familiar | 3248 | 3235 | 3251 | 3255 | 118 | 115 |
| 35 | Held out | 3123 | 3194 | 3176 | 3183 | 177 | 124 |
| 36 | Familiar | 3227 | 3157 | 3305 | 3286 | 249 | 171 |
| 36 | Held out | 3095 | 2991 | 3091 | 3095 | 196 | 200 |
| 37 | Familiar | 3235 | 3248 | 3282 | 3280 | 195 | 148 |
| 37 | Held out | 3035 | 3012 | 3055 | 3097 | 173 | 153 |
| 38 | Familiar | 3165 | 3153 | 3225 | 3227 | 182 | 122 |
| 38 | Held out | 2925 | 3061 | 3042 | 3053 | 249 | 132 |
| 39 | Familiar | 3235 | 3270 | 3303 | 3303 | 167 | 99 |
| 39 | Held out | 2913 | 2902 | 2978 | 2962 | 175 | 110 |
| 40 | Familiar | 3305 | 3258 | 3276 | 3252 | 57 | 86 |
| 40 | Held out | 3051 | 3014 | 3062 | 3052 | 125 | 114 |
| 41 | Familiar | 3399 | 3442 | 3457 | 3462 | 192 | 134 |
| 41 | Held out | 2987 | 3062 | 3042 | 2998 | 195 | 140 |
| 42 | Familiar | 3269 | 3295 | 3319 | 3327 | 151 | 101 |
| 42 | Held out | 2974 | 2978 | 3051 | 3070 | 171 | 94 |
| 43 | Familiar | 3192 | 3211 | 3242 | 3219 | 272 | 222 |
| 43 | Held out | 3056 | 3056 | 3051 | 3054 | 236 | 241 |
| 44 | Familiar | 3237 | 3331 | 3263 | 3284 | 116 | 90 |
| 44 | Held out | 3224 | 3137 | 3244 | 3207 | 131 | 111 |
| 45 | Familiar | 3337 | 3396 | 3411 | 3452 | 234 | 160 |
| 45 | Held out | 2910 | 2975 | 3005 | 2955 | 266 | 171 |
| 46 | Familiar | 3127 | 3127 | 3110 | 3148 | 228 | 245 |
| 46 | Held out | 3077 | 3128 | 3174 | 3153 | 290 | 193 |
| 47 | Familiar | 3120 | 3090 | 3128 | 3130 | 158 | 150 |
| 47 | Held out | 3083 | 3148 | 3154 | 3146 | 209 | 138 |
| 48 | Familiar | 3287 | 3279 | 3272 | 3303 | 135 | 150 |
| 48 | Held out | 2967 | 3013 | 3064 | 3068 | 263 | 166 |
| 49 | Familiar | 3165 | 3109 | 3150 | 3146 | 155 | 170 |
| 49 | Held out | 3068 | 3049 | 3109 | 3119 | 261 | 220 |
| 50 | Familiar | 3328 | 3256 | 3313 | 3340 | 135 | 150 |
| 50 | Held out | 3076 | 3116 | 3059 | 3064 | 207 | 224 |
| 51 | Familiar | 3232 | 3231 | 3296 | 3295 | 180 | 116 |
| 51 | Held out | 3026 | 3068 | 3115 | 3081 | 208 | 119 |
| 52 | Familiar | 3276 | 3335 | 3305 | 3275 | 142 | 113 |
| 52 | Held out | 3129 | 3097 | 3104 | 3111 | 137 | 162 |
| 53 | Familiar | 3204 | 3209 | 3296 | 3284 | 181 | 89 |
| 53 | Held out | 3150 | 3219 | 3238 | 3220 | 195 | 107 |
| 54 | Familiar | 3206 | 3206 | 3194 | 3214 | 207 | 219 |
| 54 | Held out | 3040 | 3166 | 3131 | 3167 | 319 | 228 |
| 55 | Familiar | 3178 | 3240 | 3214 | 3208 | 229 | 193 |
| 55 | Held out | 3084 | 3119 | 3148 | 3195 | 285 | 221 |
| 56 | Familiar | 3219 | 3281 | 3268 | 3306 | 208 | 159 |
| 56 | Held out | 2905 | 2978 | 2956 | 3000 | 202 | 151 |
| 57 | Familiar | 3500 | 3489 | 3465 | 3461 | 231 | 266 |
| 57 | Held out | 2999 | 2915 | 2902 | 2880 | 152 | 249 |
| 58 | Familiar | 3213 | 3244 | 3217 | 3227 | 188 | 184 |
| 58 | Held out | 2925 | 2886 | 2941 | 2957 | 203 | 187 |
| 59 | Familiar | 3413 | 3451 | 3440 | 3486 | 188 | 161 |
| 59 | Held out | 3016 | 3091 | 3111 | 3134 | 197 | 102 |
| 60 | Familiar | 3297 | 3238 | 3180 | 3240 | 135 | 252 |
| 60 | Held out | 3107 | 3065 | 3133 | 3141 | 213 | 187 |
| 61 | Familiar | 3273 | 3280 | 3290 | 3316 | 150 | 133 |
| 61 | Held out | 3304 | 3265 | 3225 | 3320 | 141 | 220 |
| 62 | Familiar | 3252 | 3235 | 3314 | 3352 | 94 | 32 |
| 62 | Held out | 3116 | 3089 | 3150 | 3118 | 91 | 57 |
| 63 | Familiar | 3497 | 3407 | 3488 | 3428 | 162 | 171 |
| 63 | Held out | 2894 | 2983 | 2981 | 2980 | 193 | 106 |
| 64 | Familiar | 3484 | 3525 | 3539 | 3552 | 125 | 70 |
| 64 | Held out | 2990 | 3078 | 3074 | 3067 | 232 | 148 |
