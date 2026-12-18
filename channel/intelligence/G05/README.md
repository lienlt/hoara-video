# G05 · Targeted Implementation Discovery

HÓA RA Living Cutaway 3D · Khảo sát sơ bộ, chưa phê duyệt tích hợp hàng loạt. **0 component mới được nghiệm thu. 0/16 bài đạt đối chuẩn.** Các lần thử kỹ thuật G04 vẫn có giá trị trong phạm vi fixture.

- [27 nguồn](sources.csv) giữ nguyên SRC01–SRC27. SRC01–13 kế thừa từ báo cáo đầu vào, giấy phép ở các dòng này chưa được tái xác nhận. ID thuộc G05, tách khỏi ID của báo cáo biên tập.
- [30 tệp đối chiếu](files.json) lưu repo, commit và Git blob. Tra theo https://github.com/{repo}/blob/{commit}/{path}. Đây là mốc đọc mã hoặc tài liệu. Việc phân phối cần kiểm cả dependency, dữ liệu, thông báo bản quyền và phạm vi sử dụng tại phiên bản được chọn.
- [28 component đề xuất](components.csv) gồm 5 + 5 + 5 + 3 + 5 + 3 + 2. [Sáu sprint](sprints.csv) tham chiếu [T01–T16](../README.md). ParallelReality thuộc WP04, do WP05 dùng trong T12. T09A và T13A/B là ca con. Thiết lập QA từ Sprint 01.
- Chỉ lấy thuật toán, dữ liệu hoặc module tối thiểu. Motion Educator là điểm thử cho các adapter JavaScript. Giữ đường sản xuất Blender Python và FFmpeg hiện tại. Không tự chuyển renderer, cài toàn bộ framework hoặc cấp PASS từ bảng nguồn.

## WP05 · Trường, vi mô và đối chứng

### SRC14 · VTK.js · ACQUIRE + ADAPT

ImageData giữ extent, origin, spacing, direction, scalar và đơn vị. Kiểm số mẫu bằng tích kích thước lưới, phân biệt point data với cell data. ImageMarchingCubes nhận contourValue, mergePoints và lựa chọn pháp tuyến. Với cạnh đổi dấu quanh ngưỡng c, nội suy vị trí theo (c−s0)/(s1−s0), xử lý cạnh bằng giá trị theo quy ước của bộ trích xuất. Dùng PolyData để lấy điểm và connectivity. Bóc số đỉnh đầu mỗi cell và tam giác hóa trước khi tạo BufferGeometry index. Kiểm trục, winding, normals, tỷ lệ và tránh biến đổi world hai lần. ColorTransferFunction dùng cùng miền giá trị và đơn vị qua các frame.

T13A dùng trường nhiệt với điều kiện đầu, biên và hệ số đã ghi. Tách hai lượt kiểm. Giữ thời gian, đổi ngưỡng và đối chiếu vị trí trên lát cắt với giá trị nội suy. Giữ ngưỡng, đổi thời gian để quan sát lan nhiệt. Kiểm thêm ngưỡng ngoài miền phải không sinh bề mặt. Không suy ra phương trình truyền nhiệt từ Marching Cubes.

### SRC15 · VTK · Tính trước ngoài trình duyệt

Đã đọc header vtkStreamTracer, vtkRungeKutta4 và vtkRungeKutta45. Đầu vào gồm trường vector, thời điểm, hệ tọa độ, seed, hướng, đơn vị bước và giới hạn. Tích phân theo độ dài cung, chuẩn hóa vận tốc để tính tiếp tuyến, dừng ở biên, vận tốc dưới ngưỡng hoặc MaximumPropagation. Chọn SetIntegrationDirection, RK4 bước cố định hoặc RK45 có điều chỉnh sai số. Lưu tọa độ, độ dài, thuộc tính và lý do dừng. Nhập bằng BufferGeometry hoặc TubeGeometry, tránh làm trơn xuyên thành vật cản.

T13B kiểm siphon, khí qua quạt và khí quanh vật cản. Đối chiếu tiếp tuyến với vector tại điểm, kiểm biên vật rắn và hội tụ khi giảm bước. Streamline giữ thời điểm cố định. Pathline giải dx/dt = v(x,t) theo thời gian thực. Không gán tốc độ chạy hiệu ứng cho tốc độ vật lý.

### SRC16–18 · Micro World

- Mol* tại commit e6918d9 có createGaussianSurfaceMesh và createMolecularSurfaceMesh dưới packages/graphics/src/repr/structure/visual/. Đường cũ src/mol-repr/structure/visual/ không tồn tại tại commit này. Giữ nguồn tọa độ chung khi đổi biểu diễn, ghi loại mặt, độ phân giải, bán kính và mức mật độ. Hai loại mặt có ý nghĩa khác nhau. Khả năng export độc lập, parser và chi phí bộ nhớ còn cần thử.
- [RCSB](https://www.rcsb.org/pages/policies) là nguồn dữ liệu. Mỗi mục cần PDB ID, ngày và phiên bản, metadata nghiên cứu, phương pháp xác định, assembly ID, model/chain, đơn vị Å, chuyển đổi trục và scale, quyền từng nguồn phụ, hash và giới hạn diễn giải. CC0 của dữ liệu kho không cấp phép chung cho nội dung ngoài. T09A dùng cùng một cấu trúc protein có định danh ở hai chế độ, kiểm mốc và khoảng cách tương đối. Không suy ra động học từ cấu trúc tĩnh.
- CellPACK tại commit 5b614e0 có Environment.pack_grid, check_new_placement và update_after_place. LICENSE gốc là MIT. Kiểm riêng recipe và dữ liệu. So với createTissue trong kit/engine/tissue3d.js trước khi thêm logic vùng, phân bố và va chạm. T09 kiểm ranh giới, tỷ lệ và khả năng tái lập. Hạt trang trí không đại diện cho bằng chứng sinh học.

### SRC19 · EXTEND

[Mốc vendor](../../../UPSTREAM_MANIFEST.md) là 7ff07ee71d02ebc31ffc128da5a59351c413b1fd. motion.js dùng createFilm với timeline tạm dừng, clock.js có seed và đồng hồ ảo. Dùng createStage3D và parts3d.rng. Mỗi nhánh có RNG riêng khởi tạo cùng seed. Không dùng chung một RNG tiêu thụ tuần tự. Tạo hai instance từ cùng snapshot. Ghi diff chỉ cho phép một tham số can thiệp trước khi tính hệ quả.

T12 dùng cùng nhân vật, tư thế, ánh sáng màn hình, độ khép mí, camera và frame. Chỉ thay lịch chớp. Lịch là minh họa. Kết quả cần Claim Ledger, không tự gán tần suất hay mức khô. Kiểm âm tính bằng hai nhánh giống hệt trước khi đổi biến.

## WP06 · Ánh sáng và hoàn thiện

- SRC20/21. Vendor khóa three 0.170.0. Đã kiểm tag r170 tại commit beab9e8, gồm GTAOPass(scene,camera,width,height,parameters,aoParameters,pdParameters), updateGtaoMaterial, EffectComposer, RenderPass, SMAAPass, BokehPass, LUTPass và OutputPass. Tạo thử nghiệm tách biệt. Render scene gốc rồi thêm từng pass, lưu lại ảnh cùng camera, seed và frame. Kiểm depth, clipping, stencil, alpha, viền halo và chi phí trên SwiftShader. Không ghép chồng bóng làm bẩn pastel. SMAA xử lý không gian, cần kiểm rung riêng theo thời gian.
- stage3d.js đã đặt ACESFilmicToneMapping, exposure và có makeDof. Giữ một nhánh DOF. Xác định duy nhất một nơi thực hiện tone mapping và mã hóa đầu ra. Kiểm miền màu mong đợi của LUT và SMAA trước khi chọn thứ tự. Dùng applyLook trong look.js để tra palette và finish từng template.
- SRC22. Xác nhận metadata [PAV Studio 03](https://api.polyhaven.com/files/pav_studio_03) và [Poly Haven Studio](https://api.polyhaven.com/files/poly_haven_studio), [CC0 của tài sản](https://polyhaven.com/license). Tệp HDR 1K có MD5 công bố lần lượt 3ed3ec416701f2861ded5817b2273dc2 và a1065f613cb6e0388d82a99dcee23d3b. Chưa tải HDRI. Thử RGBELoader → PMREMGenerator.fromEquirectangular → scene.environment, giải phóng tài nguyên. So 1K trước 2K, ban đầu chỉ đổi môi trường. Tinh chỉnh key/fill/rim ở lượt riêng.
- SRC23. Tham chiếu Config.getProcessor của OpenColorIO. Ghi không gian đầu vào, phép tính scene-linear, cấu hình, view/display transform và đầu ra. Không cài OCIO vào JavaScript. T14 so cùng palette dưới cảnh sáng, tối, vi mô, mặt cắt. Đánh giá bóng tiếp xúc, chi tiết highlight, độ rõ vật liệu, hướng sáng và chi phí từng frame. Giữ bản chuẩn đã duyệt để đối chiếu.

## WP07 · Kiểm định ngay từ Sprint 01

- SRC24. index.js có pixelmatch, colorDelta và xử lý anti-alias. Ghi kích thước, threshold, includeAA, vùng loại trừ, tỷ lệ sai khác và ảnh diff. Không tự thay baseline. Chênh lệch pixel cần người xem xét về mặt mỹ thuật.
- SRC25. kit/tools/render.mjs dùng Playwright Chromium. Chụp bằng page.evaluate để đặt thời gian, chờ asset và video sẵn sàng rồi page.screenshot. toHaveScreenshot cần Playwright Test riêng. T16 so cùng frame của lượt tuần tự, nhảy ngẫu nhiên và chia đoạn, gồm mép đoạn. Khóa phiên bản browser, OS, font, DPR, GPU, seed, fps, thời gian, cache và hash asset. So lossless trước encode. Kiểm lịch sử DOF, hạt và PRNG khi nhảy. Ghi lý do mỗi sai khác.
- SRC26. Đã kiểm FFmpeg 7.1.5-0+deb13u1 cục bộ có --enable-gpl, framemd5, ssim, psnr, blackdetect, freezedetect, silencedetect, loudnorm và ebur128. Kiểm lại binary nếu phân phối. Dùng ffprobe, decode với -xerror và checksum trước. So SSIM/PSNR chỉ khi cùng căn thời gian, kích thước và màu. Đo loudness trước khi normalize trên bản sao. Các ngưỡng 0,1 s đen và 0,5 s đứng hình là tín hiệu rà soát, đối chiếu khoảng nghỉ chủ ý. Cảnh không có audio ghi N/A.
- SRC27. Mở rộng kit/tools/doctor.mjs, test.mjs, check.mjs, lookmatch.mjs và analysis.mjs. Tái dùng probeVideo, decodeVideo, activity, mismatch, looks. scripts/validate-clip.sh hiện cố định 20 ảnh 1920×1080 ở 10 fps. Không dùng kết quả đó để duyệt phim dọc 30 fps.
- Thử đọc [mẫu F03 của G04](../G04.md) bằng probeVideo và decodeVideo ở 30 fps. Motion Educator và framemd5 cùng ghi nhận 120 khung, 202×360, 4 giây. Không phát hiện đoạn đen hoặc đứng hình ở hai ngưỡng trên. Không có tiếng. Chưa thử ba cách render T16, chưa có baseline thẩm mỹ.

## G05B · Hồ sơ bắt buộc trước khi tích hợp

Nguồn → commit hoặc phiên bản asset → file → class → function → thuật toán → tham số, đơn vị → dependency → giấy phép và nghĩa vụ → adapter → test fixture → render, bằng chứng và người duyệt. Ghi thiếu ở đúng trường. Chưa có ma trận đầy đủ cho 96 kỹ thuật. Không coi repo là component đã đạt.

Ưu tiên WP01 và WP02. Thử cùng nhân vật với bộ biểu cảm, thao tác cầm cốc và căn bếp Việt Nam. Kiểm hình khối, rig mặt, vật liệu, diễn xuất và ánh sáng qua từng góc máy rồi dựng Style Proof. LIÊN là lựa chọn cho bài thử, không khóa toàn kênh. Không có nguồn đơn lẻ nào được xác minh đủ để bảo đảm chất lượng đó từ một prompt.
