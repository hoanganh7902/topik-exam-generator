Bản mở rộng, cập nhật 09/12/2026. Dành cho người tích hợp hoặc nạp bộ thẻ tự động. Các ID, tên và URL mẫu cần thay bằng dữ liệu thật; không có token hay mật khẩu thật trong bộ tài liệu.

# 1\. Bắt đầu trên Dev

Chỉ dùng https://dev.miwizapp.com trong các ví dụ chạy thử. Trang web đã đăng nhập là https://dev.miwiz.net; đây là host giao diện, không phải Base URL của API. Script kèm theo cố định host Dev và từ chối host khác.

Bộ tài liệu gồm file Word, bản Markdown, miwiz\_content\_api.py và thư mục examples/. Chạy các lệnh từ thư mục chứa script và thư mục examples. Script dùng Python 3 tiêu chuẩn, không cài thêm thư viện, không đọc .env.

## Lấy access token

**POST /api/v2/auth/login**, không cần Bearer trước đó. Body gồm identifier (email hoặc số điện thoại) và password. Token nằm ở data.access\_token, không phải data.token.

{"identifier":"test-account@example.com","password":"REPLACE\_WITH\_TEST\_PASSWORD"}

Truyền thông tin qua biến môi trường của tiến trình chạy. Có thể dùng các lệnh Bash sau để nhập kín, tránh gõ mật khẩu/token thật vào câu lệnh lưu trong shell history:

read -r -p 'Tài khoản Dev: ' MIWIZ\_IDENTIFIER

read -r -s -p 'Mật khẩu Dev: ' MIWIZ\_PASSWORD; echo

export MIWIZ\_IDENTIFIER MIWIZ\_PASSWORD

export MIWIZ\_ACCESS\_TOKEN="$(python3 miwiz\_content\_api.py token)"

unset MIWIZ\_PASSWORD

python3 miwiz\_content\_api.py auth-check

Chạy đoạn nhập trên trong Bash, kể cả khi terminal mặc định là zsh. Lệnh token chỉ dùng trong phép gán ở trên; không chạy riêng nếu không muốn token hiện ra màn hình. Script không lưu token vào file, không tự lấy token từ Chrome, không đọc cấu hình .env. Nếu đã có token, nhập kín trực tiếp:

read -r -s -p 'Access token Dev: ' MIWIZ\_ACCESS\_TOKEN; echo

export MIWIZ\_ACCESS\_TOKEN

python3 miwiz\_content\_api.py auth-check

auth-check phải trả authenticated: true trước khi tạo dữ liệu. Đăng nhập sẵn trên web không tự cấp token cho một tiến trình Python hoặc terminal khác. Token được dùng cho các API v1 và v2 cùng hệ thống Dev; không gửi nó tới GCS trong bước tải bytes. Endpoint đăng nhập giới hạn 10 lần/10 phút theo tài khoản, vì vậy lấy token một lần rồi tái sử dụng trong phiên chạy.

## Header và quy ước response

Authorization: Bearer \<MIWIZ\_ACCESS\_TOKEN\>

Content-Type: application/json

Accept: application/json

V2 thường trả {success:true,data:...}. V1 không thống nhất envelope: chi tiết lesson/topic là object trực tiếp, tạo topic chỉ trả message, upload trả trực tiếp url, fields, get\_url. Không dùng cùng một đường dẫn data.id cho mọi API. Với upload multipart tới GCS, để thư viện tự đặt boundary, không đặt Content-Type JSON.

# 2\. Danh sách endpoint

Mọi đường dẫn dưới đây ghép với host Dev. Các request ghi nội dung yêu cầu quyền sở hữu lesson/deck tương ứng.

| **Nhóm**           | **HTTP** | **Đường dẫn**                                        | **Kết quả cần đọc**                              |
| ------------------ | -------- | ---------------------------------------------------- | ------------------------------------------------ |
| Token              | POST     | /api/v2/auth/login                                   | data.access\_token                               |
| Tài khoản          | GET      | /api/v2/users/me                                     | Xác nhận token hợp lệ                            |
| Tạo lesson         | POST     | /api/v2/lessons                                      | data.lesson\_id                                  |
| Sửa lesson         | PATCH    | /api/v2/lessons/:id                                  | data.lesson                                      |
| Xoá lesson         | DELETE   | /api/v2/lessons/:id                                  | data.deleted                                     |
| Đọc lesson         | GET      | /api/lession/:id                                     | Object lesson trực tiếp, giữ đúng chữ lession    |
| Bài liên quan      | GET      | /api/lession/:id/related                             | Danh sách bài liên quan, v1                      |
| Tạo deck           | POST     | /api/v2/decks                                        | data.deck.id                                     |
| Sửa deck           | PATCH    | /api/v2/decks/:id                                    | data.deck                                        |
| Xoá deck           | DELETE   | /api/v2/decks/:id                                    | data.deleted                                     |
| Đọc deck           | GET      | /api/deck/:id                                        | data.deck                                        |
| Deck của tôi       | GET      | /api/deck/my?page=1\&limit=100                       | data.decks, meta.pagination                      |
| Deck của lesson    | GET      | /api/v2/lessons/:id/decks                            | data.decks                                       |
| Gắn deck           | POST     | /api/v2/decks/:id/link                               | Body {lesson\_id}; data.deck                     |
| Bỏ liên kết deck   | POST     | /api/v2/decks/:id/unlink                             | data.deck                                        |
| Tạo thẻ            | POST     | /api/v2/decks/:deckId/cards                          | data.flashcard.id                                |
| Sửa thẻ            | PATCH    | /api/v2/decks/:deckId/cards/:cardId                  | data.flashcard                                   |
| Xoá thẻ            | DELETE   | /api/v2/decks/:deckId/cards/:cardId                  | data.deleted, data.flashcard\_count              |
| Xếp thứ tự thẻ     | PUT      | /api/v2/decks/:deckId/cards/order                    | Body {flashcard\_ids:\[...\]}                    |
| Đọc một thẻ        | GET      | /api/flashcard/:cardId                               | data.flashcard                                   |
| Đọc thẻ của deck   | GET      | /api/flashcard/:deckId/get-by-deck?page=1\&limit=100 | data.flashcards, meta.pagination                 |
| Policy upload      | POST     | /api/upload/signed-url                               | url, fields, get\_url trực tiếp                  |
| Danh sách lĩnh vực | GET      | /api/field/filter?page=1\&limit=100                  | Chọn field của tài khoản test                    |
| Tạo topic          | POST     | /api/topic                                           | HTTP 201 và message; không bảo đảm có ID         |
| Danh sách topic    | GET      | /api/topic?field\_id=:fieldId\&page=1\&limit=100     | topics\[\].id, total\_records                    |
| Đọc topic          | GET      | /api/topic/:id                                       | Object topic trực tiếp                           |
| Sửa topic          | PUT      | /api/topic/:id                                       | Body topic\_name, topic\_color                   |
| Xoá topic          | DELETE   | /api/topic/:id                                       | Chỉ dùng cho topic thử riêng đã kiểm tra phạm vi |

Các API ghi v2 hỗ trợ cả alias số ít và số nhiều trong mã nguồn hiện tại; tài liệu dùng số nhiều nhất quán. Không suy ra GET /api/v2/decks/:id/cards hay GET /api/v2/lessons/:id từ endpoint ghi: các route đó không có trong module đang đối chiếu. Dùng API đọc v1 trong bảng.

# 3\. Tạo lesson

**POST /api/v2/lessons**

Các trường thường dùng:

| **Trường** | **Kiểu**   | **Bắt buộc** | **Ý nghĩa**                                               |
| ---------- | ---------- | ------------ | --------------------------------------------------------- |
| name       | string     | Có           | Tên bài học, ít nhất 1 ký tự.                             |
| audience   | string     | Có           | public hoặc only\_me.                                     |
| topic\_id  | integer    | Không        | ID thư mục thuộc người gọi. Bỏ qua để lưu vào My library. |
| content    | string     | Không        | Nội dung bài học, có thể là HTML.                         |
| type       | string     | Không        | lesson, book hoặc file; mặc định lesson.                  |
| keywords   | string\[\] | Không        | Danh sách từ khoá.                                        |

Các trường khác được hỗ trợ: price, thumbnail, thumbnail2, visualization, visualizeimage, file\_name, attachments, relates, reminder. Các ví dụ dưới đây dùng lesson thông thường.

## Ví dụ cURL

Dùng biến MIWIZ\_ACCESS\_TOKEN đã thiết lập ở phần xác thực. Ví dụ gọi Dev:

curl --request POST 'https://dev.miwizapp.com/api/v2/lessons' \\

\--header "Authorization: Bearer $MIWIZ\_ACCESS\_TOKEN" \\

\--header 'Content-Type: application/json' \\

\--data-raw '{

"name": "Bài học tiếng Anh",

"audience": "only\_me",

"type": "lesson",

"content": "\<p\>Nội dung bài học\</p\>",

"keywords": \["english", "vocabulary"\]

}'

## Response thành công

Ví dụ rút gọn, chỉ thể hiện các trường cần đọc:

{

"success": true,

"data": {

"lesson\_id": 12345,

"lesson": { "id": 12345 },

"audience\_downgraded": false

}

}

lesson thực tế chứa thêm thông tin bài học. Nếu yêu cầu public nhưng lĩnh vực chứa thư mục đang riêng tư, backend có thể lưu bài học thành only\_me và trả audience\_downgraded: true.

Với loại book hoặc file, cần file\_name; nội dung chỉ là URL PDF có thể được tự nhận diện là loại file. Các file đính kèm và lời nhắc có quy tắc riêng ngoài ví dụ cơ bản này.

# 4\. Tạo deck

**POST /api/v2/decks**

API này tạo thông tin bộ thẻ. Thêm flashcard là thao tác riêng.

Các trường thường dùng:

| **Trường**  | **Kiểu**   | **Bắt buộc** | **Ý nghĩa**                                              |
| ----------- | ---------- | ------------ | -------------------------------------------------------- |
| title       | string     | Có           | Tên bộ thẻ, không chỉ có khoảng trắng; tối đa 255 ký tự. |
| lesson\_id  | integer    | Không        | Gắn vào lesson thuộc người gọi; bỏ qua để tạo độc lập.   |
| description | string     | Không        | Mô tả bộ thẻ.                                            |
| is\_public  | boolean    | Không        | Mặc định false khi tạo độc lập.                          |
| price       | number     | Không        | Từ 0 đến 1000; mặc định 0.                               |
| tags        | string\[\] | Không        | Danh sách nhãn.                                          |

Các trường khác được hỗ trợ: thumbnail, level (1–3), type, test\_time, enable\_srs, exam\_date. Nếu enable\_srs: true, cần có exam\_date.

## Ví dụ cURL

Thay 12345 bằng data.lesson\_id nhận từ bước tạo lesson:

curl --request POST 'https://dev.miwizapp.com/api/v2/decks' \\

\--header "Authorization: Bearer $MIWIZ\_ACCESS\_TOKEN" \\

\--header 'Content-Type: application/json' \\

\--data-raw '{

"title": "Từ vựng tiếng Anh",

"description": "Bộ từ vựng cơ bản",

"lesson\_id": 12345,

"is\_public": false,

"price": 0,

"tags": \["english", "vocabulary"\]

}'

## Response thành công

Ví dụ rút gọn, chỉ thể hiện các trường cần đọc:

{

"success": true,

"data": {

"deck": { "id": 67890 }

}

}

deck thực tế chứa thêm thông tin bộ thẻ. Khi truyền lesson\_id, backend lấy quyền công khai theo audience của lesson, kể cả khi request gửi is\_public khác. Lesson phải thuộc người gọi.

Gửi boolean JSON cho is\_public (true hoặc false), thay vì chuỗi "true" hoặc "false". Nên gửi price dưới dạng số.

# 5\. Tạo, sửa và xoá flashcard

## Cấu trúc thẻ

deckId nằm trên URL; body v2 không cần deck\_id. Bắt buộc có question, type (số nguyên 1–9) và answers không rỗng. Mọi đáp án phải có answer\_text không rỗng, ngoại trừ type 8 có thể chỉ dùng ảnh. Dùng tên trường answer\_text, không dùng content thay cho đáp án.

| **Trường**             | **Dạng dữ liệu và cách dùng**                                                   |
| ---------------------- | ------------------------------------------------------------------------------- |
| question               | Chuỗi câu hỏi; có thể chứa cú pháp MathJax theo nội dung hiển thị.              |
| type                   | 1–9 theo bảng phía dưới.                                                        |
| question\_files        | {files:\[{url,type,file\_name}\]} cho audio/ảnh của câu hỏi.                    |
| answers                | Mảng {answer\_text,is\_correct,order\_index,answer\_files,explanation?}.        |
| answer\_files          | {files:\[{url,type,file\_name}\]}; không có file thì {files:\[\]}.              |
| explanation của thẻ    | Nên dùng {text:"...",files:\[...\]} như UI đọc; không phải mảng đáp án.         |
| explanation của đáp án | Chuỗi giải thích riêng cho đáp án.                                              |
| metadata               | Dữ liệu mở rộng; type 9 yêu cầu metadata.option.                                |
| order\_index           | Thứ tự thẻ; có thể bỏ để backend cấp tiếp. Khi tạo, 0 cũng được hiểu là tự cấp. |

File của thẻ dùng url và type: "audio" hoặc "image"; file đính kèm lesson dùng cấu trúc khác (file\_path, file\_type). PDF đặt vào lesson/attachments, không dùng làm đáp án ảnh.

## Chín loại thẻ

| **Type** | **Tên trên web**     | **Payload hợp lệ nên dùng**                                                                   |
| -------- | -------------------- | --------------------------------------------------------------------------------------------- |
| 1        | Nhớ - quên           | Một đáp án để lật xem, có answer\_text và is\_correct=true.                                   |
| 2        | Trắc nghiệm          | 2–4 lựa chọn, thường 3–4; đúng một đáp án true.                                               |
| 3        | Tự luận              | Một đáp án mẫu có answer\_text.                                                               |
| 4        | Đúng sai             | Hai lựa chọn Đúng/Sai, một đáp án true.                                                       |
| 5        | Chọn nhiều đáp án    | Ít nhất hai đáp án true; nên có lựa chọn sai để phân biệt.                                    |
| 6        | Sắp xếp              | Ít nhất hai đáp án; order\_index xác định thứ tự đúng.                                        |
| 7        | Xếp từ               | Một câu để tách và sắp từ; tối đa 45 từ, 400 ký tự; đáp án một từ dài 2–45 ký tự.             |
| 8        | Trắc nghiệm hình ảnh | 2–4 đáp án, đúng một đáp án true; mỗi đáp án có ít nhất một file type=image.                  |
| 9        | Luyện viết Hanzi     | Đúng một đáp án là một chữ Hán; metadata.option là easy hoặc hard; question tối đa 100 ký tự. |

Các giới hạn type 5, 7, 8, 9 ở trên được backend kiểm tra rõ trong card.rules.ts. Với type 1, 2, 3, 4, 6, bảng mô tả cấu trúc nên dùng theo cách học trên UI; không coi mọi số lượng lựa chọn khuyến nghị là validation cứng của API.

Ví dụ đầy đủ cho từng loại nằm ở examples/card-type-1.json đến examples/card-type-9.json; file examples/cards-types-1-9.json chứa cả chín payload. Đây là mẫu schema, không phải bộ 70/104 câu đã soạn. Các placeholder ${AUDIO\_URL}, ${IMAGE\_A\_URL}, ${IMAGE\_B\_URL} phải được thay bằng URL upload thật; script hỗ trợ thay từ biến môi trường và dừng trước khi gửi nếu còn thiếu.

## Trắc nghiệm có audio và giải thích

{

"question": "Chọn nghĩa đúng của opportunity",

"type": 2,

"answers": \[

{

"answer\_text": "cơ hội",

"is\_correct": true,

"order\_index": 0,

"answer\_files": {

"files": \[\]

}

},

{

"answer\_text": "thử thách",

"is\_correct": false,

"order\_index": 1,

"answer\_files": {

"files": \[\]

}

},

{

"answer\_text": "thất bại",

"is\_correct": false,

"order\_index": 2,

"answer\_files": {

"files": \[\]

}

}

\],

"question\_files": {

"files": \[

{

"url": "${AUDIO\_URL}",

"type": "audio",

"file\_name": "question.mp3"

}

\]

},

"explanation": {

"text": "Opportunity nghĩa là cơ hội.",

"files": \[\]

}

}

## Trắc nghiệm hình ảnh

Ảnh đáp án đặt trong answers\[\].answer\_files.files, không chỉ đặt ở question\_files. Nên dùng câu hỏi chữ và audio ở type 8; UI dùng thanh câu hỏi gọn. Payload mẫu:

{

"question": "Chọn hình quả táo",

"type": 8,

"answers": \[

{

"answer\_text": "Apple",

"is\_correct": true,

"order\_index": 0,

"answer\_files": {

"files": \[

{

"url": "${IMAGE\_A\_URL}",

"type": "image",

"file\_name": "apple.png"

}

\]

}

},

{

"answer\_text": "Banana",

"is\_correct": false,

"order\_index": 1,

"answer\_files": {

"files": \[

{

"url": "${IMAGE\_B\_URL}",

"type": "image",

"file\_name": "banana.png"

}

\]

}

}

\],

"question\_files": {

"files": \[

{

"url": "${AUDIO\_URL}",

"type": "audio",

"file\_name": "question.mp3"

}

\]

},

"explanation": {

"text": "Hình Apple là quả táo.",

"files": \[\]

}

}

## Gọi tạo thẻ

python3 miwiz\_content\_api.py request POST \\

"/api/v2/decks/$DECK\_ID/cards" \\

\--json examples/card-type-2.json

Thành công HTTP 200, success: true, đọc data.flashcard.id. Response data.flashcard có id, deck\_id, question, type, question\_files, explanation, metadata và answers với ID đáp án đã lưu.

## Sửa và xoá thẻ

python3 miwiz\_content\_api.py request PATCH \\

"/api/v2/decks/$DECK\_ID/cards/$CARD\_ID" \\

\--json examples/card-patch.json

python3 miwiz\_content\_api.py request GET "/api/flashcard/$CARD\_ID"

python3 miwiz\_content\_api.py request DELETE \\

"/api/v2/decks/$DECK\_ID/cards/$CARD\_ID"

PATCH là từng phần: bỏ trường nào thì giữ trường đó. Nếu gửi answers, backend thay toàn bộ mảng đáp án và cấp lại ID đáp án; vì vậy gửi đầy đủ đáp án muốn giữ và đọc lại response. Nếu đổi type, phải cung cấp bộ đáp án/metadata hợp lệ cho loại mới. Type 9 chỉ đặt easy/hard trong metadata.option, không đặt option ở ngoài hoặc ở đáp án.

DELETE trả data: {flashcard\_id, deleted:true, flashcard\_count} và cập nhật số thẻ. Thao tác là xoá logic; không khẳng định bytes audio/ảnh đã bị xoá khỏi storage.

# 6\. Upload audio, ảnh và PDF

Luồng web hiện dùng **v1** POST /api/upload/signed-url. Không dùng POST /api/v2/uploads cho flashcard/lesson trong bộ này: registry v2 chưa có scope lesson-file, flashcard-image hay audio dành cho luồng này, dù có profile AUDIO/DOCUMENT.

## Xin policy rồi upload bytes

Bước 1, gửi Bearer và body JSON tới API Dev:

{"file\_extension":"mp3","content\_type":"audio/mpeg"}

Các cặp thông dụng: mp3/audio/mpeg, png/image/png, jpg/image/jpeg, webp/image/webp, pdf/application/pdf. file\_extension là token thuần gồm 1–10 chữ/số, không gồm dấu chấm hoặc đường dẫn.

API v1 trả object trực tiếp gồm url, fields (key và các trường ký GCS), get\_url. Policy hết hạn sau khoảng 5 phút theo mã nguồn. Response không nằm dưới data; get\_url là URL để lưu vào nội dung, còn url là địa chỉ POST bytes.

Bước 2, tạo multipart form chứa tất cả fields đúng như response, rồi thêm file sau cùng và POST đến url. Không gửi Bearer token Miwiz sang GCS, không ghép lại/đoán giá trị chữ ký, không log toàn bộ policy. Sau HTTP 2xx mới dùng URL công khai.

Script thực hiện hai bước này, in metadata của file, không in các trường ký:

python3 miwiz\_content\_api.py upload ./question.mp3 --content-type audio/mpeg

python3 miwiz\_content\_api.py upload ./apple.png --content-type image/png

python3 miwiz\_content\_api.py upload ./lesson.pdf --content-type application/pdf

Kết quả gồm file\_name, file\_path, file\_type, size. Lấy file\_path để đặt vào biến môi trường; các URL này không phải token:

export AUDIO\_URL='REPLACE\_WITH\_UPLOADED\_MP3\_URL'

export IMAGE\_A\_URL='REPLACE\_WITH\_UPLOADED\_APPLE\_URL'

export IMAGE\_B\_URL='REPLACE\_WITH\_UPLOADED\_BANANA\_URL'

export PDF\_URL='REPLACE\_WITH\_UPLOADED\_PDF\_URL'

Script đặt giới hạn phía client là 15 MiB/file để ví dụ chạy gọn. Đây không phải cam kết backend v1 đang enforce cùng giới hạn: policy v1 không khai báo cùng allowlist MIME/content-length-range như registry v2. Không gán giới hạn 10 MiB/20 MiB của profile v2 cho route v1.

## Gắn PDF vào lesson

File examples/lesson-attachments.json dùng body:

{"attachments":\[{"file\_name":"lesson.pdf","file\_type":"pdf","file\_path":"${PDF\_URL}","size":1024}\]}

Thay size bằng số bytes thật từ upload. Gửi PATCH lesson, sau đó GET đọc lại:

python3 miwiz\_content\_api.py request PATCH \\

"/api/v2/lessons/$LESSON\_ID" --json examples/lesson-attachments.json

python3 miwiz\_content\_api.py request GET "/api/lession/$LESSON\_ID"

attachments là danh sách thay thế: gửi đủ các file muốn giữ; attachments: \[\] xoá danh sách đính kèm của lesson. Mỗi phần tử cần file\_name, file\_type và file\_path. Việc bỏ một attachment hoặc xoá nội dung không chứng minh file vật lý đã bị xoá.

# 7\. Chủ đề và liên kết hai bài T2

## Tạo và tìm topic\_id

Chọn FIELD\_ID thuộc tài khoản test từ GET /api/field/filter. Không dùng ngẫu nhiên field của người khác. Thay số 123 trong examples/topic-create.json bằng field thực tế:

{"field\_id":123,"topic\_name":"API-DEV-TEST-Topic","topic\_color":"\#3563E9"}

python3 miwiz\_content\_api.py request POST /api/topic --json examples/topic-create.json

python3 miwiz\_content\_api.py request GET \\

"/api/topic?field\_id=$FIELD\_ID\&page=1\&limit=100"

POST topic hiện trả HTTP 201 với message, không có ID bảo đảm. Tìm topic vừa tạo theo tên duy nhất trong topics\[\], lấy topics\[\].id; phân trang tiếp nếu cần theo total\_records. Có thể GET /api/topic/$TOPIC\_ID để xác nhận. Gửi topic\_id đó khi tạo hoặc PATCH lesson. Nếu không cần thư mục riêng thì bỏ topic\_id để dùng My library, tránh tạo thêm topic.

## Liên kết hai lesson

Tạo hai lesson A, B rồi PATCH A:

{"relates":\[12345\]}

Ở đây 12345 là ID B, không phải deck ID hay topic ID. Dùng examples/lesson-relates.json sau khi thay ID thực tế:

python3 miwiz\_content\_api.py request PATCH \\

"/api/v2/lessons/$LESSON\_A\_ID" --json examples/lesson-relates.json

python3 miwiz\_content\_api.py request GET "/api/lession/$LESSON\_A\_ID"

python3 miwiz\_content\_api.py request GET \\

"/api/lession/$LESSON\_A\_ID/related?page=1\&limit=100"

relates thay toàn bộ danh sách liên quan, không phải lệnh append. Nếu muốn A liên quan B và B liên quan A, PATCH cả hai hướng với danh sách đầy đủ muốn giữ. Backend bỏ trùng/tự liên kết và chỉ lưu bài mà người gọi nhìn thấy; vì vậy phải đọc lại để kiểm tra. API related v1 hiện trả HTTP 201 cho GET, không được coi status này là lỗi chỉ vì là GET.

Liên kết deck với lesson khác với liên kết hai lesson. Với deck đã có sẵn dùng POST /api/v2/decks/$DECK\_ID/link với {lesson\_id:12345}; bỏ liên kết dùng POST /api/v2/decks/$DECK\_ID/unlink. PATCH deck không nhận lesson\_id để đổi liên kết.

# 8\. Sửa, dọn bộ dở và đọc lại

Dùng các file JSON mẫu, chỉ thay ID bằng tài nguyên do phiên test này tạo:

python3 miwiz\_content\_api.py request PATCH \\

"/api/v2/lessons/$LESSON\_ID" --json examples/lesson-patch.json

python3 miwiz\_content\_api.py request PATCH \\

"/api/v2/decks/$DECK\_ID" --json examples/deck-patch.json

python3 miwiz\_content\_api.py request GET "/api/deck/$DECK\_ID"

python3 miwiz\_content\_api.py request GET \\

"/api/flashcard/$DECK\_ID/get-by-deck?page=1\&limit=100"

Lesson PATCH giữ nguyên trường không gửi; attachments, relates và reminder khi gửi là danh sách thay thế. Deck PATCH giữ thumbnail nếu không gửi trường thumbnail. Quyền công khai của deck gắn lesson theo audience lesson.

Danh sách thẻ nằm ở data.flashcards, tổng số ở meta.pagination.total, số trang ở meta.pagination.last\_page. Bộ 104 thẻ với limit=100 cần đọc ít nhất trang 1 và 2; không kết luận thiếu 4 thẻ chỉ từ trang đầu. Đếm cả ID duy nhất và kiểm tra type, question, answer\_text, is\_correct, files, explanation.

Để dọn thử nghiệm: xoá từng thẻ nếu cần kiểm chứng API thẻ, rồi xoá deck, cuối cùng xoá lesson. Xoá lesson không xoá deck đã gắn: backend giữ deck và đặt lesson\_id về null. Xoá deck là xoá logic và kết thúc lịch ôn liên quan. Không dùng dọn thử nghiệm để xóa bộ thật hoặc topic dùng chung.

python3 miwiz\_content\_api.py request DELETE "/api/v2/decks/$DECK\_ID"

python3 miwiz\_content\_api.py request DELETE "/api/v2/lessons/$LESSON\_ID"

DELETE lesson trả {success:true,data:{lesson\_id,deleted:true}}; DELETE deck trả {success:true,data:{deck\_id,deleted:true}}. Đọc lại có thể trả 404 sau xoá. Đây không phải API purge tệp GCS.

# 9\. Nạp 70 hoặc 104 thẻ

Chưa thấy endpoint batch tạo thẻ trong card.routes.ts hiện tại. Gửi một POST cho mỗi thẻ, tuần tự; không gửi mảng 70/104 phần tử vào route tạo một thẻ. Script kèm theo thực hiện vòng lặp này.

Chuẩn bị file my-70-cards.json hoặc my-104-cards.json là mảng payload như examples/cards-types-1-9.json, nhưng có đúng 70/104 câu thật. Upload tài sản trước, thay URL hoặc đặt biến môi trường như phần upload.

python3 miwiz\_content\_api.py bulk-cards "$DECK\_ID" my-70-cards.json \\

\--expect-count 70 --results progress-70.json

python3 miwiz\_content\_api.py bulk-cards "$DECK\_ID" my-104-cards.json \\

\--expect-count 104 --results progress-104.json

File progress chỉ lưu deck\_id, hash input, index và card\_id; không lưu token, mật khẩu hoặc policy ký. Khi bị gián đoạn, kiểm tra các thẻ đã lưu rồi tiếp tục với cùng file input, cùng URL tài sản và cùng deck:

python3 miwiz\_content\_api.py bulk-cards "$DECK\_ID" my-70-cards.json \\

\--expect-count 70 --results progress-70.json --resume

Script dừng ở lỗi đầu tiên, không tự retry POST và không gửi lại các index đã ghi nhận. Nếu mất response hoặc tiến trình chết giữa lúc server lưu thẻ và ghi progress, có thể đã tạo thêm một thẻ chưa ghi ID: phải GET đọc lại, đối chiếu rồi mới tiếp tục. Guard chống trùng 5 giây của API không thay thế idempotency lâu dài. Script cũng chặn payload trùng trong file; không tự sinh câu hỏi khác để đủ số lượng.

Sau nạp, gọi API đọc thẻ qua tất cả trang, kiểm tra tổng 70/104 và ID duy nhất. Giữ file progress để đối chiếu/xoá đúng tài nguyên của lần nạp đó.

# 10\. Mức kiểm chứng và nguồn

Kiểm tra cục bộ đã thực hiện: 9 payload mẫu qua CreateCardDto và checkCardCreate thật của backend; 4 payload sai quy tắc type 5/7/8/9 bị từ chối. Script bàn giao đạt 8 kiểm tra runtime bằng HTTP giả lập: đích Dev, header, không gửi Bearer tới storage, lưu/tiếp tục progress, dừng khi response không chắc chắn, kiểm tra số lượng và ẩn secret khỏi output thường. Đây là kiểm tra payload/script, không phải bằng chứng CRUD đã chạy trên Dev.

python3 -m unittest discover -s . -p test\_miwiz\_content\_api.py -v

Đã gọi thật trên Dev ngày 09/12/2026:

| **Request**                       | **Kết quả thực tế**                                  |
| --------------------------------- | ---------------------------------------------------- |
| GET /api/v2/health                | HTTP 200, healthy; database và Redis connected=true. |
| GET /api/v2/users/me không Bearer | HTTP 401, code AUTH\_004.                            |

Chưa chạy thành công chuỗi CRUD/upload có xác thực và chưa nạp 70/104 thẻ thật. Phiên web trong Chrome chưa được dùng làm token của tiến trình kiểm thử. Không có thao tác ghi nào lên Production hoặc Dev trong lần đối chiếu này. Các ví dụ nội dung/ID là minh hoạ, không phải response ghi thực tế. Khi chạy bằng token tài khoản test, bổ sung kết quả từng bước vào báo cáo riêng thay vì đổi nhãn thành “đã kiểm thử” chỉ vì có mã nguồn.

Nguồn: miwiz-api commit 95e82200, src/modules/{auth,lesson,deck,uploads}; istudy-api, routes/controllers/services của upload, topic, field, lession, deck, flashcard; web, src/api/upload-file, src/api/topic, api-routes-collection.ts và type-field.tsx.

## Thumbnail bài học — xác minh ngày 2026-12-11

Miwiz web hiện chỉ dùng `thumbnail2` cho ảnh bài học; `thumbnail` là trường cũ, có URL trong đó chưa chứng minh ảnh hiển thị. Khi tạo/sửa bài, gửi `thumbnail2: URL` (đồng thời giữ `thumbnail: URL` để tương thích). GET có thể trả `thumbnail2` dạng chuỗi/mảng/đối tượng tệp; chuẩn hóa bằng `lesson_thumbnail_src` trước đối chiếu. Đã kiểm trực tiếp trên web bài T1-0001 và T2-0001: ảnh xanh/vàng hiển thị.
